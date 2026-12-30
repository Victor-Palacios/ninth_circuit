"""Merge opinions the court posted more than once under different docket numbers.

Consolidated petitions are often decided in one disposition that the court posts
once per docket number, e.g. Felix-Garcia v. Blanche as both
.../2026/12/08/25-7278.pdf and .../26-1039.pdf. Each link becomes its own row,
so the same opinion is classified, extracted and counted twice.

How a duplicate is found: rows in all_opinions with the same filing date and
case title are candidates; they are duplicates only if their PDFs have the same
text. The text is compared, not the title, so related petitions decided in
separate dispositions are left alone.

What happens to each set of duplicates:
  * One row is kept: the one already extracted in asylum_cases if there is one,
    else the one in asylum_cases, else the lowest docket number.
  * The kept row's docket number lists them all, kept row's first
    ("25-7278, 26-1039"), in all_opinions.case_number and asylum_cases.docket_no.
  * The other rows are deleted from asylum_cases and all_opinions. Before that,
    the full rows are appended to logs/opinion_duplicates.jsonl, and fetch.py
    skips those links so the daily fetch does not add them back.

Without --apply it only prints what it would do.

Usage:
  python -m pipeline.dedupe_opinions [--since YYYY-MM-DD] [--apply]
"""

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

LOG = Path(__file__).resolve().parent.parent / "logs" / "opinion_duplicates.jsonl"
PAGE = 1000


def known_duplicate_links(log: Path = LOG) -> set[str]:
    """Links already merged into another row (fetch.py skips these)."""
    if not log.exists():
        return set()
    return {r["link"] for line in log.read_text().splitlines() if line.strip()
            for r in json.loads(line)["removed"]}


def norm_title(title: str | None) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def docket_numbers(value: str | None) -> list[str]:
    return [d.strip() for d in (value or "").split(",") if d.strip()]


def docket_key(d: str) -> tuple:
    """Sort "9-123" before "25-7278" before "26-1039"."""
    return tuple(int(p) if p.isdigit() else p for p in re.split(r"(\d+)", d))


def text_hash(url: str) -> str | None:
    """Hash of the PDF's text with whitespace collapsed; None if it can't be read."""
    import pymupdf  # here, so fetch.py can import this module without it

    try:
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        doc = pymupdf.open(stream=r.content, filetype="pdf")
        text = " ".join("".join(p.get_text() for p in doc).split())
        doc.close()
    except Exception as e:
        print(f"  could not read {url}: {e}")
        return None
    return hashlib.sha256(text.encode()).hexdigest() if text else None


def candidate_groups(opinions: list[dict]) -> list[list[dict]]:
    """Rows sharing a filing date and case title (more than one link)."""
    groups = defaultdict(list)
    for o in opinions:
        if o.get("date_filed") and norm_title(o.get("case_title")):
            groups[(o["date_filed"], norm_title(o["case_title"]))].append(o)
    return [g for g in groups.values() if len({o["link"] for o in g}) > 1]


def plan_merge(rows: list[dict], cases: dict[str, dict]) -> dict:
    """Pick the row to keep and the merged docket numbers for one set of duplicates.

    rows: all_opinions rows with identical text. cases: asylum_cases rows by link.
    """
    def rank(o):
        c = cases.get(o["link"])
        first = (docket_numbers(o.get("case_number")) or [""])[0]
        return (c is None or c.get("char_count") is None, c is None,
                docket_key(first), o["link"])

    rows = sorted(rows, key=rank)
    keep, drop = rows[0], rows[1:]
    dockets = docket_numbers(keep.get("case_number"))
    for o in drop:
        dockets += docket_numbers(o.get("case_number"))
    dockets = dockets[:1] + sorted(set(dockets[1:]) - set(dockets[:1]), key=docket_key)
    labels = {o.get("asylum_related") for o in rows}
    return {"keep": keep, "drop": drop, "case_number": ", ".join(dockets),
            "labels_differ": len(labels) > 1}


def fetch_all(supabase, table: str, cols: str, since: str | None = None) -> list[dict]:
    out, start = [], 0
    while True:
        q = supabase.table(table).select(cols)
        if since:
            q = q.gte("date_filed", since)
        batch = q.order("link").range(start, start + PAGE - 1).execute().data
        out += batch
        if len(batch) < PAGE:
            return out
        start += PAGE


def apply_merge(supabase, step: dict, cases: dict[str, dict]) -> None:
    keep, drop = step["keep"], step["drop"]
    removed = [{"link": o["link"], "all_opinions": o, "asylum_cases": cases.get(o["link"])}
               for o in drop]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "kept": keep["link"],
                            "case_number": step["case_number"], "removed": removed},
                           default=str) + "\n")
    supabase.table("all_opinions").update({"case_number": step["case_number"]}) \
        .eq("link", keep["link"]).execute()
    if keep["link"] in cases:
        supabase.table("asylum_cases").update({"docket_no": step["case_number"]}) \
            .eq("link", keep["link"]).execute()
    for o in drop:
        supabase.table("asylum_cases").delete().eq("link", o["link"]).execute()
        supabase.table("all_opinions").delete().eq("link", o["link"]).execute()


def main() -> None:
    from lib.supabase_client import get_client

    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="only opinions filed on or after this date")
    ap.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    args = ap.parse_args()

    supabase = get_client()
    opinions = fetch_all(supabase, "all_opinions",
                         "link,case_title,case_number,date_filed,published_status,asylum_related",
                         args.since)
    groups = candidate_groups(opinions)
    print(f"{len(opinions)} opinions; {len(groups)} share a filing date and title with another link.")

    steps = []
    for g in groups:
        by_hash = defaultdict(list)
        for o in g:
            h = text_hash(o["link"])
            if h:
                by_hash[h].append(o)
        for same in by_hash.values():
            if len(same) > 1:
                steps.append(same)

    cases = {}
    links = [o["link"] for same in steps for o in same]
    for i in range(0, len(links), 50):
        res = supabase.table("asylum_cases").select("*").in_("link", links[i:i + 50]).execute()
        cases.update({c["link"]: c for c in res.data})

    plans = [plan_merge(same, cases) for same in steps]
    n_drop = sum(len(p["drop"]) for p in plans)
    print(f"{len(plans)} opinions posted more than once; {n_drop} extra rows to remove.\n")
    for p in plans:
        k = p["keep"]
        print(f"- {k['date_filed']} {k.get('case_title')} -> docket {p['case_number']}")
        print(f"    keep   {k['link']} (asylum_cases: {'yes' if k['link'] in cases else 'no'})")
        for o in p["drop"]:
            print(f"    remove {o['link']} (asylum_cases: {'yes' if o['link'] in cases else 'no'})")
        if p["labels_differ"]:
            print("    NOTE: the copies were classified differently; the kept row's label stands.")

    if not args.apply:
        print("\nDry run: nothing changed. Re-run with --apply to merge.")
        return
    for p in plans:
        apply_merge(supabase, p, cases)
    print(f"\nMerged {len(plans)} opinions; removed {n_drop} rows. Log: {LOG}")


if __name__ == "__main__":
    main()
