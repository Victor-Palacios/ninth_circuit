"""Keyword pre-filter tests."""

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
