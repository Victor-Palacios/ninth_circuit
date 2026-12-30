"""Run-status tests — a run where every case errored must never be reported as success.

Regression for the NVIDIA jobs that kept emailing "✅ success" after the model
reached end of life (HTTP 410) and every case failed.
"""

from unittest.mock import MagicMock, patch

import pytest

from pipeline.notify import parse_summary, resolve_status
from pipeline.run_status import exit_code, run_outcome, should_stop_early, stop_label

GONE = ("Error code: 410 - {'type': 'about:blank', 'title': 'Gone', 'status': 410, "
        "'detail': \"The model 'meta/llama-3.3-70b-instruct' has reached its end of life\"}")

EXTRACT_ALL_FAILED = (
    "Extracted: 0  Errors: 2  Pending: 2\n"
    "Provider: openai  Model: llama-3.3-70b-instruct\n\n"
    "ERRORS (2):\n"
    f"  https://cdn.ca9.uscourts.gov/datastore/memoranda/2026/08/24/23-2164.pdf — {GONE}\n"
    f"  https://cdn.ca9.uscourts.gov/datastore/memoranda/2026/08/24/21-70027.pdf — {GONE}\n"
)

CLASSIFY_ALL_FAILED = (
    "Model: llama-3.3-70b-instruct\nRange: None to None\n"
    "Classified 0/843 opinions\nErrors: 1\nAsylum-related: 0\n"
)


class TestRunOutcome:
    def test_all_errors_is_failure(self):
        assert run_outcome(processed=0, errors=2) == "failure"
        assert exit_code(processed=0, errors=2) == 1

    def test_some_errors_is_partial(self):
        assert run_outcome(processed=5, errors=1) == "partial"
        assert exit_code(processed=5, errors=1) == 0

    def test_clean_run_is_success(self):
        assert run_outcome(processed=5, errors=0) == "success"
        assert run_outcome(processed=0, errors=0) == "success"  # nothing pending

    @pytest.mark.parametrize("err", [GONE, "Error code: 404 - model not found",
                                     "Error code: 401 - bad key", "Error code: 429"])
    def test_provider_wide_errors_stop_early(self, err):
        assert should_stop_early(err)

    def test_nvidia_degraded_model_stops_early_and_is_explained(self):
        err = ("Error code: 400 - {'status': 400, 'title': 'Bad Request', 'detail': \"Function id "
               "'948fe171-ce7a-4332-8bc0-5e14e90259f9': DEGRADED function cannot be invoked\"}")
        assert should_stop_early(err)
        label = stop_label("provider_error", err[:200])
        assert "temporarily down" in label and "next run retries" in label
        assert not should_stop_early("Error code: 400 - some other bad request")

    def test_nvidia_account_404_stops_early_and_is_explained(self):
        err = ("Error code: 404 - {'status': 404, 'title': 'Not Found', 'detail': \"Function "
               "'8c5526a6-7ce6-4d65-b5d6-62c72144cf15': Not found for account 'X'\"}")
        assert should_stop_early(err)
        assert "refuses calls from this account" in stop_label("provider_error", err[:200])

    def test_single_pdf_failure_does_not_stop(self):
        assert not should_stop_early("404 Client Error: Not Found for url: https://x.pdf")


class TestNotifyStatus:
    def test_extract_all_failed_is_failure_even_if_job_succeeded(self):
        summary, _ = parse_summary(EXTRACT_ALL_FAILED)
        assert resolve_status("success", summary) == "failure"

    def test_classify_all_failed_is_failure_even_if_job_succeeded(self):
        summary, _ = parse_summary(CLASSIFY_ALL_FAILED)
        assert resolve_status("success", summary) == "failure"

    def test_failed_job_is_failure(self):
        assert resolve_status("failure", "Extracted: 3  Errors: 0") == "failure"

    def test_partial(self):
        assert resolve_status("success", "Extracted: 3  Errors: 1  Pending: 4") == "partial"

    def test_success(self):
        assert resolve_status("success", "Extracted: 4  Errors: 0  Pending: 4") == "success"

    def test_error_lines_are_not_listed_as_asylum_cases(self):
        summary, links = parse_summary(
            EXTRACT_ALL_FAILED + "https://cdn.ca9.uscourts.gov/datastore/opinions/ok.pdf\n")
        assert links == ["https://cdn.ca9.uscourts.gov/datastore/opinions/ok.pdf"]
        assert "23-2164.pdf — Error code: 410" in summary


class TestClassifyFreeStopsOnDeadModel:
    @patch("pipeline.classify_free.insert_into_asylum_cases")
    @patch("pipeline.classify_free.classify_opinion")
    @patch("pipeline.classify_free.fetch_unclassified")
    @patch("pipeline.classify_free.get_client")
    def test_stops_on_410_and_reports_errors(self, mock_get_client, mock_fetch, mock_classify,
                                             mock_insert, env_provider, tmp_path, monkeypatch):
        summary_file = tmp_path / "summary.txt"
        monkeypatch.setenv("CLASSIFY_SUMMARY_FILE", str(summary_file))
        mock_get_client.return_value = MagicMock()
        mock_fetch.return_value = [
            {"link": f"https://{i}.pdf", "case_title": f"Case {i}"} for i in range(3)
        ]
        mock_classify.side_effect = Exception(GONE)

        from pipeline.classify_free import run
        stats: dict = {}
        assert run(stats=stats) == 0

        assert mock_classify.call_count == 1  # stopped after the first 410
        assert {k: stats[k] for k in ("classified", "errors", "pending")} == {
            "classified": 0, "errors": 1, "pending": 3}
        assert stats["stop_reason"] == "provider_error"
        assert exit_code(stats["classified"], stats["errors"]) == 1
        summary, _ = parse_summary(summary_file.read_text())
        assert resolve_status("success", summary) == "failure"


class TestExtractMainExitsNonZero:
    def test_exits_1_when_every_case_errored(self, monkeypatch):
        import pipeline.extract as extract

        def fake_run(**kwargs):
            kwargs["stats"].update(extracted=0, errors=2, pending=2)
            return 0

        monkeypatch.setattr(extract, "run", fake_run)
        monkeypatch.setattr("sys.argv", ["extract", "--provider", "openai"])
        with pytest.raises(SystemExit) as exc:
            extract.main()
        assert exc.value.code == 1

    def test_exits_0_when_some_cases_extracted(self, monkeypatch):
        import pipeline.extract as extract

        def fake_run(**kwargs):
            kwargs["stats"].update(extracted=1, errors=1, pending=2)
            return 1

        monkeypatch.setattr(extract, "run", fake_run)
        monkeypatch.setattr("sys.argv", ["extract", "--provider", "openai"])
        with pytest.raises(SystemExit) as exc:
            extract.main()
        assert exc.value.code == 0
