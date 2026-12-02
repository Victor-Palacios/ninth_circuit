"""Correct opinions that were wrongly classified as asylum-related.

For each link: sets all_opinions.asylum_related = false (classifying_model
"manual-correction"), and removes the opinion from asylum_cases (plus any
extraction_runs rows, which reference it). Before changing anything it appends
the old rows to logs/label_corrections.jsonl, so every correction can be
reviewed or undone.

Without --apply it only prints what it would change.

Usage: python -m pipeline.relabel_not_asylum --reason "..." [--apply] LINK [LINK ...]
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.supabase_client import get_client

LOG = Path("logs/label_corrections.jsonl")


def snapshot(supabase, link: str) -> dict:
    def rows(table):
        try:
            return supabase.table(table).select("*").eq("link", link).execute().data
        except Exception as e:  # noqa: BLE001 — e.g. table missing
            return [{"error": str(e)[:200]}]
    return {t: rows(t) for t in ("all_opinions", "asylum_cases", "extraction_runs")}


def correct(supabase, link: str, reason: str, apply: bool) -> dict:
    before = snapshot(supabase, link)
    opinion = before["all_opinions"]
    if not opinion or "error" in opinion[0]:
        raise SystemExit(f"Not found in all_opinions: {link}")
    record = {"at": datetime.now(timezone.utc).isoformat(), "link": link, "reason": reason,
              "old_asylum_related": opinion[0].get("asylum_related"),
              "old_classifying_model": opinion[0].get("classifying_model"),
              "new_asylum_related": False, "before": before}
    print(json.dumps(record, indent=1, default=str))
    if not apply:
        print("Dry run: nothing changed.")
        return record

    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps(record, default=str) + "\n")
    if before["extraction_runs"] and "error" not in before["extraction_runs"][0]:
        supabase.table("extraction_runs").delete().eq("link", link).execute()
    supabase.table("asylum_cases").delete().eq("link", link).execute()
    supabase.table("all_opinions").update({
        "asylum_related": False,
        "classified_at": record["at"],
        "classifying_model": "manual-correction",
    }).eq("link", link).execute()

    after = snapshot(supabase, link)
    ok = (after["all_opinions"][0]["asylum_related"] is False and not after["asylum_cases"])
    print(f"Applied: asylum_related={after['all_opinions'][0]['asylum_related']}, "
          f"asylum_cases rows left={len(after['asylum_cases'])}")
    if not ok:
        raise SystemExit(f"Correction did not take effect for {link}")
    return record


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("links", nargs="+")
    ap.add_argument("--reason", required=True)
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    supabase = get_client()
    for link in args.links:
        correct(supabase, link, args.reason, args.apply)


if __name__ == "__main__":
    main()
