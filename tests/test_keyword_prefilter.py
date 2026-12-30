"""Keyword pre-filter tests."""

import pytest

from pipeline.keyword_prefilter import V2_PATTERN, has_asylum_keywords, matched_keywords, normalize


def test_matches_core_terms():
    for text in ["applied for asylum", "withholding of removal", "Convention Against Torture",
                 "feared persecution", "refugee status", "8 U.S.C. § 1158",
                 "8 U.S.C. § 1231(b)(3)", "her CAT claim"]:
        assert has_asylum_keywords(text), text


def test_cat_is_case_sensitive():
    assert not has_asylum_keywords("the cat sat on the mat")


def test_joins_words_split_across_pdf_lines():
    assert normalize("persecu-\n  tion") == "persecution"
    assert has_asylum_keywords("he sought asy-\nlum")


def test_no_keywords():
    assert not has_asylum_keywords("An FLSA collective action about tipped wages.")
    assert matched_keywords("nothing relevant here") == set()


def test_v2_catches_immigration_cases_without_asylum_words():
    for text in ["denying her motion to reopen removal proceedings",
                 "Agency No. A087-957-047 ORDER",
                 "Petitioner seeks review of the Board of Immigration Appeals' decision",
                 "failed to show materially changed country conditions"]:
        assert not has_asylum_keywords(text)
        assert has_asylum_keywords(text, V2_PATTERN), text


def test_v2_ignores_lowercase_ins():
    assert not has_asylum_keywords("the ins and outs of contract law", V2_PATTERN)


class TestClassifierPrefilter:
    """KEYWORD_PREFILTER=v2: no keyword anywhere -> not asylum-related, no model call."""

    NON_ASYLUM = ("This appeal concerns overtime wages under the Fair Labor Standards Act. "
                  "The district court granted summary judgment for the employer. " * 10)
    ASYLUM_LATE = NON_ASYLUM * 20 + " The Board of Immigration Appeals denied the motion to reopen."

    def _run(self, monkeypatch, tmp_path, texts):
        from unittest.mock import MagicMock

        import pipeline.classify_free as cf
        for k, v in {"PROVIDER_API_KEY": "k", "PROVIDER_BASE_URL": "https://x/v1", "MODEL": "m",
                     "MODEL_LABEL": "model-label", "KEYWORD_PREFILTER": "v2",
                     "CLASSIFY_SUMMARY_FILE": str(tmp_path / "s.txt")}.items():
            monkeypatch.setenv(k, v)
        supabase = MagicMock()
        monkeypatch.setattr(cf, "get_client", lambda: supabase)
        monkeypatch.setattr(cf, "fetch_unclassified", lambda *a: [
            {"link": f"https://{i}.pdf"} for i in range(len(texts))])
        monkeypatch.setattr(cf, "full_text_from_pdf", lambda link: texts[int(link[8])])
        monkeypatch.setattr(cf, "insert_into_asylum_cases", MagicMock())
        model_calls = []
        monkeypatch.setattr(cf, "classify_opinion",
                            lambda client, model, link, text=None: model_calls.append(text) or True)
        stats: dict = {}
        cf.run(stats=stats)
        updates = [c.args[0] for c in supabase.table.return_value.update.call_args_list]
        return stats, model_calls, updates, (tmp_path / "s.txt").read_text()

    def test_no_keywords_skips_model(self, monkeypatch, tmp_path):
        stats, calls, updates, summary = self._run(monkeypatch, tmp_path, [self.NON_ASYLUM])
        assert calls == []
        assert updates[0]["asylum_related"] is False
        assert updates[0]["classifying_model"] == "keyword-prefilter-v2"
        assert (stats["classified"], stats["prefiltered"]) == (1, 1)
        assert "Decided by keyword pre-filter (no keywords, so no model call): 1" in summary

    def test_keyword_beyond_model_window_still_goes_to_model(self, monkeypatch, tmp_path):
        stats, calls, updates, _ = self._run(monkeypatch, tmp_path, [self.ASYLUM_LATE])
        assert len(calls) == 1 and calls[0] == self.ASYLUM_LATE  # downloaded once, passed through
        assert updates[0]["classifying_model"] == "model-label"
        assert stats["prefiltered"] == 0

    def test_short_text_is_never_skipped(self, monkeypatch, tmp_path):
        _, calls, _, _ = self._run(monkeypatch, tmp_path, ["Order. Affirmed."])
        assert len(calls) == 1

    def test_unknown_version_is_rejected(self, monkeypatch, tmp_path):
        monkeypatch.setenv("KEYWORD_PREFILTER", "v9")
        import pipeline.classify_free as cf
        for k in ("PROVIDER_API_KEY", "PROVIDER_BASE_URL", "MODEL", "MODEL_LABEL"):
            monkeypatch.setenv(k, "x")
        with pytest.raises(RuntimeError, match="KEYWORD_PREFILTER"):
            cf.run()
