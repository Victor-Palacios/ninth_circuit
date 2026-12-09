"""Merging one opinion posted under several docket numbers (pipeline/dedupe_opinions.py)."""
import json

from pipeline import dedupe_opinions as d

BASE = "https://cdn.ca9.uscourts.gov/datastore/memoranda/2026/12/08/"


def row(docket, title="VICTOR ALFONSO FELIX-GARCIA v. TODD BLANCHE", date="2026-12-08", label=True):
    return {"link": f"{BASE}{docket}.pdf", "case_title": title, "case_number": docket,
            "date_filed": date, "asylum_related": label}


def test_candidates_need_same_date_and_title():
    rows = [row("25-7278"), row("26-1039", title="Victor Alfonso Felix-Garcia v. Todd Blanche"),
            row("26-2000", date="2026-12-09"), row("26-3000", title="Someone Else v. Blanche")]
    groups = d.candidate_groups(rows)
    assert [sorted(o["case_number"] for o in g) for g in groups] == [["25-7278", "26-1039"]]


def test_keeps_extracted_row_and_lists_both_dockets():
    a, b = row("25-7278"), row("26-1039")
    cases = {a["link"]: {"char_count": None}, b["link"]: {"char_count": 6396}}
    p = d.plan_merge([a, b], cases)
    assert p["keep"]["case_number"] == "26-1039"
    assert p["case_number"] == "26-1039, 25-7278"
    assert not p["labels_differ"]


def test_both_extracted_keeps_lowest_docket():
    a, b = row("26-1039"), row("25-7278")
    cases = {a["link"]: {"char_count": 6396}, b["link"]: {"char_count": 6396}}
    p = d.plan_merge([a, b], cases)
    assert p["keep"]["case_number"] == "25-7278"
    assert p["case_number"] == "25-7278, 26-1039"
    assert [o["case_number"] for o in p["drop"]] == ["26-1039"]


def test_rerun_on_merged_row_does_not_repeat_numbers():
    a, b = row("25-7278"), row("26-1039")
    a["case_number"] = "25-7278, 26-1039"
    assert d.plan_merge([a, b], {})["case_number"] == "25-7278, 26-1039"


def test_flags_copies_classified_differently():
    assert d.plan_merge([row("25-7278"), row("26-1039", label=False)], {})["labels_differ"]


def test_known_duplicates_read_from_log(tmp_path):
    log = tmp_path / "dups.jsonl"
    log.write_text(json.dumps({"kept": BASE + "25-7278.pdf",
                               "removed": [{"link": BASE + "26-1039.pdf"}]}) + "\n")
    assert d.known_duplicate_links(log) == {BASE + "26-1039.pdf"}
    assert d.known_duplicate_links(tmp_path / "missing.jsonl") == set()
