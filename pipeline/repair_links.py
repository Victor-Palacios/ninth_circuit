"""Repair opinion links that no longer resolve (HTTP 404 on the court's site).

Each repair is "OLD=>NEW" (the court moved or renamed the PDF) or "OLD=>GONE"
(the PDF was withdrawn and is nowhere on the site):

  * NEW already in all_opinions -> OLD is a duplicate and is deleted.
  * NEW not in all_opinions     -> OLD's link is changed to NEW, and its
                                   classification is cleared so it is
                                   classified again from the right PDF.
  * GONE                        -> OLD is deleted. If the court reposts it,
                                   the daily fetch adds it again.

Opinions already in asylum_cases are not touched (they need a manual look).
Before changing anything the old rows are appended to logs/link_repairs.jsonl.
Without --apply it only prints what it would do.

Usage: python -m pipeline.repair_links [--apply] "OLD=>NEW" "OLD=>GONE" ...
"""

import argparse
import json
import sys
from urllib.parse import unquote
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.supabase_client import get_client

LOG = Path("logs/link_repairs.jsonl")


def rows(supabase, table: str, link: str) -> list[dict]:
    return supabase.table(table).select("*").eq("link", link).execute().data


def stored_link(supabase, old: str) -> str | None:
    """OLD as stored. A link with "%0A" in an error message may be stored with a
    real newline (requests encodes it when downloading), so try both forms."""
    for candidate in dict.fromkeys([old, unquote(old)]):
        if rows(supabase, "all_opinions", candidate):
            return candidate
    return None


def plan(supabase, old: str, new: str) -> dict:
    """Work out what to do with OLD, without changing anything."""
    stored = stored_link(supabase, old)
    if stored is None:
        return {"action": "skip", "why": "OLD not in all_opinions"}
    old = stored
    old_rows = rows(supabase, "all_opinions", old)
    if rows(supabase, "asylum_cases", old):
        return {"action": "skip", "why": "OLD is in asylum_cases; fix by hand"}
    if new == "GONE":
        return {"action": "delete", "why": "PDF withdrawn", "stored": old, "old_row": old_rows[0]}
    if rows(supabase, "all_opinions", new):
        return {"action": "delete", "why": "NEW already in all_opinions (duplicate)",
                "stored": old, "old_row": old_rows[0]}
    return {"action": "relink", "why": "PDF moved", "stored": old, "old_row": old_rows[0]}


def apply(supabase, old: str, new: str, step: dict) -> None:
    old = step["stored"]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "old": old,
                            "new": new, **step}, default=str) + "\n")
    if step["action"] == "delete":
        supabase.table("all_opinions").delete().eq("link", old).execute()
    elif step["action"] == "relink":
        supabase.table("all_opinions").update({
            "link": new, "asylum_related": None, "classified_at": None,
            "classifying_model": None,
        }).eq("link", old).execute()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("repairs", nargs="+", help='"OLD=>NEW" or "OLD=>GONE"')
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    supabase = get_client()
    for repair in args.repairs:
        old, sep, new = repair.partition("=>")
        if not sep or not old.strip() or not new.strip():
            raise SystemExit(f"Bad repair (expected OLD=>NEW or OLD=>GONE): {repair}")
        old, new = old.strip(), new.strip()
        step = plan(supabase, old, new)
        print(f"{step['action'].upper():7} {old}\n        -> {new}  ({step['why']})")
        if step.get("old_row"):
            print("        row:", json.dumps(step["old_row"], default=str))
        if args.apply and step["action"] != "skip":
            apply(supabase, old, new, step)
            print("        applied")
    if not args.apply:
        print("Dry run: nothing changed.")


if __name__ == "__main__":
    main()
