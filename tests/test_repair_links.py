"""Broken-link handling: links are cleaned on insert; repairs never duplicate rows."""

from unittest.mock import MagicMock

from pipeline import repair_links as rl
from pipeline.fetch import clean_link, insert_opinions

BAD = "https://cdn.ca9.uscourts.gov/datastore/opinions/2023/10/10/23-55805%0A.pdf"
GOOD = "https://cdn.ca9.uscourts.gov/datastore/opinions/2023/10/10/23-55805.pdf"


def test_clean_link_removes_encoded_and_raw_line_breaks():
    assert clean_link(BAD) == GOOD
    assert clean_link(GOOD.replace(".pdf", "\n.pdf")) == GOOD
    assert clean_link(f"  {GOOD}\r\n") == GOOD
    assert clean_link(GOOD.replace("23-55805", "23-55805%20x")).endswith("%20x.pdf")  # spaces kept


def test_insert_cleans_links_and_fills_case_number():
    sb = MagicMock()
    ops = [{"link": BAD, "case_number": None}]
    insert_opinions(sb, ops)
    sent = sb.table.return_value.upsert.call_args[0][0]
    assert sent[0]["link"] == GOOD and sent[0]["case_number"] == "23-55805"


def _db(tables):
    sb = MagicMock()

    def table(name):
        t = MagicMock()
        t.select.return_value.eq.side_effect = lambda col, link: MagicMock(
            execute=MagicMock(return_value=MagicMock(data=tables.get(name, {}).get(link, []))))
        return t
    sb.table.side_effect = table
    return sb


def test_plan_relinks_when_new_link_is_not_stored():
    sb = _db({"all_opinions": {BAD: [{"link": BAD}]}})
    assert rl.plan(sb, BAD, GOOD)["action"] == "relink"


def test_plan_deletes_duplicate_when_new_link_already_stored():
    sb = _db({"all_opinions": {BAD: [{"link": BAD}], GOOD: [{"link": GOOD}]}})
    assert rl.plan(sb, BAD, GOOD)["action"] == "delete"


def test_plan_deletes_withdrawn_and_skips_asylum_cases():
    sb = _db({"all_opinions": {BAD: [{"link": BAD}]}})
    assert rl.plan(sb, BAD, "GONE")["action"] == "delete"
    sb = _db({"all_opinions": {BAD: [{"link": BAD}]}, "asylum_cases": {BAD: [{"link": BAD}]}})
    assert rl.plan(sb, BAD, GOOD)["action"] == "skip"
    assert rl.plan(_db({}), BAD, GOOD)["action"] == "skip"


def test_finds_link_stored_with_a_real_newline():
    stored = GOOD.replace(".pdf", "\n.pdf")
    sb = _db({"all_opinions": {stored: [{"link": stored}]}})
    step = rl.plan(sb, BAD, GOOD)
    assert step["action"] == "relink" and step["stored"] == stored
