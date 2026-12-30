"""Build a coder's follow-up spreadsheet from a JSON list of items.

Each item: document, link, feature, change ("TRUE → FALSE" or "FALSE → TRUE"),
evidence, why. Rows keep the JSON order (case by case). The "Opinion" column is a
clickable link to the court's PDF; every link is fetched first and the build
stops if any does not return a PDF.

Usage:
  python Publications/experiment_02/make_followup_sheet.py ITEMS.json OUT.xlsx --round 2
"""

import argparse
import json
import sys
from pathlib import Path

import requests
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

DEFINITIONS = {
    "asylum_requested": "Petitioner applied for asylum under INA § 208 / 8 U.S.C. § 1158, not just withholding of removal or CAT protection.",
    "withholding_requested": "Petitioner sought withholding of removal under INA § 241(b)(3).",
    "CAT_requested": "Petitioner sought protection under the Convention Against Torture under 8 C.F.R. §§ 1208.16-1208.18.",
    "protected_ground_political_opinion": "The claim is based at least in part on actual or imputed political opinion.",
    "protected_ground_particular_social_group": "The claim is based at least in part on membership in a particular social group, or PSG.",
    "past_persecution_physical_violence": "The record describes past physical violence inflicted on the petitioner, such as beatings, shootings, stabbings, or similar harm.",
    "past_persecution_death_threats": "The record describes death threats made against the petitioner.",
    "persecutor_nongovernmental_actor": "The text indicates that past persecution was, or was feared to be, carried out by a non-government actor.",
    "credibility_finding": "The IJ or BIA made an explicit credibility finding about the petitioner.",
    "bars_one_year_deadline_missed": "The opinion notes that the petitioner missed the one-year asylum filing deadline under INA § 208(a)(2)(B).",
    "nexus_requirement_met": "The IJ or BIA found that the petitioner established the required nexus: that a protected ground was, or would be, \"at least one central reason\" for the persecution (for withholding, \"a reason\").",
}
HEAD = ["#", "Document", "Opinion", "Feature (definition)", "Your label → suggested",
        "Evidence from the opinion", "Why we flagged it", "Your call", "Reasoning for your call",
        "Minutes spent"]
WIDTHS = [4, 34, 12, 60, 22, 80, 70, 26, 70, 12]
CALLS = '"Agree,Disagree,Neutral leaning Agree,Neutral leaning Disagree"'


def check_links(links: list[str]) -> None:
    bad = []
    for url in dict.fromkeys(links):
        try:
            r = requests.get(url, timeout=60)
            ok = r.status_code == 200 and r.content[:5] == b"%PDF-"
        except requests.RequestException as e:
            ok, r = False, e
        if not ok:
            bad.append(f"{url} -> {getattr(r, 'status_code', r)}")
    if bad:
        raise SystemExit("Links that do not return a PDF:\n  " + "\n  ".join(bad))
    print(f"All {len(set(links))} opinion links return a PDF.")


def instructions(n: int, rnd: int) -> list[str]:
    opening = ("Follow-up on your Experiment 2 labels" if rnd == 1
               else f"Follow-up on your Experiment 2 labels, round {rnd}")
    intro = (f"We re-read the opinions for a review of {n} of your labels where the opinion text seemed to point to a different answer."
             if rnd == 1 else
             f"Thank you for the first round. These are {n} further labels from a second review of the opinions. "
             "Several are marked as judgment calls: they turn on how a definition should be read, and your reasoning helps us settle the codebook.")
    return [
        opening, "", intro,
        "Rows are grouped by opinion. Each row shows the opinion (click \"Open PDF\"), the feature and its definition, your label and the suggested change, the passage we relied on, and why we flagged it.",
        "", "For each row:",
        "  1. Open the opinion and re-read the cited passage. Page numbers are PDF pages (the page counter in your PDF viewer).",
        "  2. In \"Your call\", choose Agree (change your label), Disagree (keep your label), or a Neutral leaning option.",
        "  3. In \"Reasoning for your call\", explain briefly. If you disagree, point to the text that supports your label.",
        "  4. In \"Minutes spent\", note roughly how long the row took.",
        "", "Your call is final either way: where you disagree, your label stands.",
        "", "As before: please don't discuss these items with other labelers, and don't use any AI or LLM tools to read the opinions or decide your answers.",
        "If you have questions, reach out to Victor.",
    ]


def build(items: list[dict], out: str, rnd: int) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Follow-up"
    ws.append(HEAD)
    fill = PatternFill("solid", fgColor="FFE8EEF7")
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = fill
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, it in enumerate(items, 1):
        feat = it["feature"]
        ws.append([i, it["document"], "Open PDF", f"{feat}\n{DEFINITIONS[feat]}", it["change"],
                   it["evidence"], it["why"], None, None, None])
        link = ws.cell(row=i + 1, column=3)
        link.hyperlink = it["link"]
        link.style = "Hyperlink"
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEFGHIJ", WIDTHS):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "D2"
    dv = DataValidation(type="list", allow_blank=True, formula1=CALLS)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{len(items) + 1}")

    info = wb.create_sheet("Instructions")
    for line in instructions(len(items), rnd):
        info.append([line])
    info["A1"].font = Font(bold=True, size=13)
    info.column_dimensions["A"].width = 120
    wb.move_sheet("Instructions", offset=-1)
    wb.active = 0
    wb.save(out)
    print(f"Wrote {out}: {len(items)} items")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("items")
    ap.add_argument("out")
    ap.add_argument("--round", type=int, default=1)
    args = ap.parse_args()
    items = json.loads(Path(args.items).read_text())
    check_links([it["link"] for it in items])
    build(items, args.out, args.round)


if __name__ == "__main__":
    sys.exit(main())
