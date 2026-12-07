"""Convert a labeler's Experiment 2 spreadsheet into results/labels_<name>.csv.

The spreadsheet has one row per opinion: the link (column "Article" or "link"),
then each of the 11 features followed by its evidence column, then Time and
Notes. Feature cells are T/F (or true/false); stray spaces are ignored. The
output has the same columns as labels_noel.csv.

Usage: python Publications/experiment_02/import_labels.py SHEET.xlsx NAME
"""

import argparse
import csv
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiment_01"))
from score import FEATURE_NAMES, to_bool  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"


def read_sheet(path: str) -> list[dict]:
    ws = openpyxl.load_workbook(path, data_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h or "").strip() for h in rows[0]]
    link_col = next(i for i, h in enumerate(header) if h.lower() in ("article", "link"))
    out = []
    for r in rows[1:]:
        if not r[link_col]:
            continue
        rec = {"link": str(r[link_col]).strip()}
        for f in FEATURE_NAMES:
            i = header.index(f)
            value = to_bool(r[i])
            if value is None:
                raise SystemExit(f"{rec['link']}: {f} is {r[i]!r}, expected T or F")
            rec[f] = "true" if value else "false"
            rec[f + "_evidence"] = str(r[i + 1] or "").strip()
        lower = [h.lower() for h in header]
        rec["time"] = str(r[lower.index("time")] or "").strip() if "time" in lower else ""
        rec["notes"] = str(r[lower.index("notes")] or "").strip() if "notes" in lower else ""
        out.append(rec)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("sheet")
    ap.add_argument("name", help="labeler's first name, lower case")
    args = ap.parse_args()
    records = read_sheet(args.sheet)
    fields = ["link"] + [c for f in FEATURE_NAMES for c in (f, f + "_evidence")] + ["time", "notes"]
    out = RESULTS / f"labels_{args.name}.csv"
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(records)
    print(f"Wrote {len(records)} cases to {out}")


if __name__ == "__main__":
    main()
