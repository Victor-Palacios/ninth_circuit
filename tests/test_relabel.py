"""Label correction: dry run changes nothing; apply logs old rows first."""

import json
from unittest.mock import MagicMock

from pipeline import relabel_not_asylum as rl

LINK = "https://cdn.ca9.uscourts.gov/datastore/opinions/2023/12/21/22-55822.pdf"


def _supabase(asylum_after):
    sb = MagicMock()
    state = {"all_opinions": [{"link": LINK, "asylum_related": True, "classifying_model": "m"}],
             "asylum_cases": [{"link": LINK}], "extraction_runs": []}

    def table(name):
        t = MagicMock()
        t.select.return_value.eq.return_value.execute.return_value.data = state[name]
        def delete():
            state[name] = [] if asylum_after is False else state[name]
            return MagicMock()
        t.delete.side_effect = delete
        def update(values):
            state[name] = [{**state[name][0], **values}]
            return MagicMock()
        t.update.side_effect = update
        return t
    sb.table.side_effect = table
    return sb, state


def test_dry_run_changes_nothing(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    sb, state = _supabase(False)
    rl.correct(sb, LINK, "mislabel", apply=False)
    assert state["all_opinions"][0]["asylum_related"] is True
    assert state["asylum_cases"] and not (tmp_path / "logs").exists()


def test_apply_relabels_removes_and_logs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    sb, state = _supabase(False)
    rl.correct(sb, LINK, "mislabel", apply=True)
    assert state["all_opinions"][0]["asylum_related"] is False
    assert state["all_opinions"][0]["classifying_model"] == "manual-correction"
    assert state["asylum_cases"] == []
    rec = json.loads((tmp_path / "logs/label_corrections.jsonl").read_text())
    assert rec["old_classifying_model"] == "m" and rec["before"]["asylum_cases"] == [{"link": LINK}]
