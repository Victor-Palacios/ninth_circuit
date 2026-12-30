"""Backlog job: stops cleanly at the rate limit, logs each run, caps weekends."""

import csv
from datetime import datetime, timezone
from unittest.mock import MagicMock, patch

import pytest

from pipeline import backlog
from pipeline.notify import parse_summary, resolve_status
from pipeline.run_status import is_rate_limited, resolve_date

RATE_LIMITED = "Error code: 429 - {'status': 429, 'title': 'Too Many Requests'}"


def _row(stage, weekday, processed, stop, errors=0):
    return {"stage": stage, "weekday": weekday, "processed": str(processed),
            "errors": str(errors), "stop_reason": stop}


class TestHelpers:
    def test_relative_date(self):
        today = datetime.now(timezone.utc).date()
        assert resolve_date("-0d") == today.isoformat()
        assert resolve_date("2020-01-01") == "2020-01-01"
        assert resolve_date("") is None and resolve_date(None) is None

    def test_rate_limit_detection(self):
        assert is_rate_limited(RATE_LIMITED)
        assert not is_rate_limited("Error code: 410 - Gone")

    def test_weekend_cap_uses_max_rate_limited_weekday(self):
        rows = [_row("classify", "Mon", 120, "rate_limit"),
                _row("classify", "Tue", 150, "rate_limit", errors=2),
                _row("classify", "Wed", 400, "backlog_empty"),   # not a limit signal
                _row("classify", "Sat", 900, "rate_limit"),      # weekends don't set it
                _row("extract", "Mon", 30, "rate_limit")]
        assert backlog.weekend_cap(rows, "classify") == 152
        assert backlog.weekend_cap(rows, "extract") == 30
        assert backlog.weekend_cap([], "classify") is None


class TestClassifyBacklogMode:
    @patch("pipeline.classify_free.insert_into_asylum_cases")
    @patch("pipeline.classify_free.classify_opinion")
    @patch("pipeline.classify_free.fetch_unclassified")
    @patch("pipeline.classify_free.get_client")
    def test_rate_limit_is_a_clean_stop(self, mock_get_client, mock_fetch, mock_classify,
                                        mock_insert, env_provider, tmp_path, monkeypatch):
        monkeypatch.setenv("BACKLOG_MODE", "1")
        monkeypatch.setenv("CLASSIFY_SUMMARY_FILE", str(tmp_path / "s.txt"))
        mock_get_client.return_value = MagicMock()
        mock_fetch.return_value = [{"link": f"https://{i}.pdf"} for i in range(5)]
        mock_classify.side_effect = [False, False, Exception(RATE_LIMITED), False, False]

        from pipeline.classify_free import run
        stats: dict = {}
        run(stats=stats)
        assert mock_classify.call_count == 3
        assert (stats["classified"], stats["errors"], stats["stop_reason"]) == (2, 0, "rate_limit")
        summary, _ = parse_summary((tmp_path / "s.txt").read_text())
        assert resolve_status("success", summary) == "success"

    @patch("pipeline.classify_free.classify_opinion")
    @patch("pipeline.classify_free.fetch_unclassified")
    @patch("pipeline.classify_free.get_client")
    def test_deadline_stops_before_next_opinion(self, mock_get_client, mock_fetch,
                                                mock_classify, env_provider, monkeypatch):
        monkeypatch.setenv("RUN_DEADLINE_EPOCH", "1")  # long past
        mock_get_client.return_value = MagicMock()
        mock_fetch.return_value = [{"link": "https://0.pdf"}]

        from pipeline.classify_free import run
        stats: dict = {}
        run(stats=stats)
        assert mock_classify.call_count == 0
        assert stats["stop_reason"] == "time_budget"


class TestBacklogMain:
    @pytest.fixture
    def fake_stages(self, monkeypatch, tmp_path):
        monkeypatch.chdir(tmp_path)
        monkeypatch.setenv("MODEL_LABEL", "m")
        for var in ("BACKLOG_MODE", "RUN_DEADLINE_EPOCH", "SUMMARY_FILE"):
            monkeypatch.setenv(var, "")  # main() sets these; register them for restore
        monkeypatch.delenv("SUMMARY_FILE")
        calls = []

        def fake(results):
            def run_stage(stage, limit, summary_path):
                calls.append((stage, limit))
                open(summary_path, "w").write(f"{stage} summary\n")
                return {"requests": 3, "prompt_tokens": 10, "completion_tokens": 5,
                        **results[stage]}
            monkeypatch.setattr(backlog, "run_stage", run_stage)
        return calls, fake

    def _set_day(self, monkeypatch, day):
        real = datetime

        class FakeDT(real):
            @classmethod
            def now(cls, tz=None):
                return real(2026, 12, day, 18, tzinfo=timezone.utc)
        monkeypatch.setattr(backlog, "datetime", FakeDT)

    def test_weekday_runs_both_stages_and_logs(self, fake_stages, monkeypatch):
        calls, fake = fake_stages
        self._set_day(monkeypatch, 2)  # Wednesday
        fake({"classify": {"processed": 300, "errors": 0, "stop_reason": "backlog_empty"},
              "extract": {"processed": 40, "errors": 1, "stop_reason": "rate_limit"}})
        assert backlog.main() == 0
        assert calls == [("classify", 1000), ("extract", 1000)]
        rows = list(csv.DictReader(open("logs/backlog_nvidia.csv")))
        assert [(r["stage"], r["weekday"], r["stop_reason"]) for r in rows] == [
            ("classify", "Wed", "backlog_empty"), ("extract", "Wed", "rate_limit")]
        summary = open("backlog_summary.txt").read()
        assert summary.startswith("Processed: 340  Errors: 1")
        assert resolve_status("success", parse_summary(summary)[0]) == "partial"

    def test_rate_limited_classify_skips_extract(self, fake_stages, monkeypatch):
        calls, fake = fake_stages
        self._set_day(monkeypatch, 2)
        fake({"classify": {"processed": 120, "errors": 0, "stop_reason": "rate_limit"}})
        assert backlog.main() == 0
        assert calls == [("classify", 1000)]

    def test_weekend_uses_weekday_cap(self, fake_stages, monkeypatch):
        calls, fake = fake_stages
        self._set_day(monkeypatch, 2)
        fake({"classify": {"processed": 120, "errors": 0, "stop_reason": "rate_limit"}})
        backlog.main()
        self._set_day(monkeypatch, 5)  # Saturday
        fake({"classify": {"processed": 120, "errors": 0, "stop_reason": "limit_reached"},
              "extract": {"processed": 3, "errors": 0, "stop_reason": "backlog_empty"}})
        backlog.main()
        assert calls[1:] == [("classify", 120), ("extract", 1000)]  # no extract cap yet
        assert [r["cap"] for r in csv.DictReader(open("logs/backlog_nvidia.csv"))] == ["", "120", ""]


class TestTimeBudget:
    def test_budget_counts_from_process_start(self, monkeypatch):
        import pipeline.run_status as rs
        monkeypatch.delenv("RUN_DEADLINE_EPOCH", raising=False)
        monkeypatch.delenv("RUN_TIME_BUDGET_MINUTES", raising=False)
        assert not rs.deadline_passed()                       # no budget set
        monkeypatch.setenv("RUN_TIME_BUDGET_MINUTES", "60")
        monkeypatch.setattr(rs, "_STARTED", rs.time.time())
        assert not rs.deadline_passed()
        monkeypatch.setattr(rs, "_STARTED", rs.time.time() - 61 * 60)
        assert rs.deadline_passed()

    def test_absolute_deadline_wins(self, monkeypatch):
        import pipeline.run_status as rs
        monkeypatch.setenv("RUN_TIME_BUDGET_MINUTES", "60")
        monkeypatch.setattr(rs, "_STARTED", rs.time.time())
        monkeypatch.setenv("RUN_DEADLINE_EPOCH", "1")
        assert rs.deadline_passed()
