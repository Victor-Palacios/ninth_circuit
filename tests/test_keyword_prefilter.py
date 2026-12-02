"""Keyword pre-filter tests."""

from pipeline.keyword_prefilter import has_asylum_keywords, matched_keywords, normalize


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
