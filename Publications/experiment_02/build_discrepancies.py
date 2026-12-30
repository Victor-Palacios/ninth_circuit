"""List the labels where models disagree with a human labeler, for review.

Two selection rules are used in the follow-up rounds (see review/README.md):
  any  - at least one of the chosen models disagrees (method A: adversarial judge,
         run with llama + mistral, the two models available for Noel's first round)
  all  - every chosen model disagrees (method B: unanimous disagreement, run with
         llama + mistral + nemotron)

Item ids (D01, D02, ...) follow the labels file's row order and the features in
alphabetical order, so the same inputs always give the same ids. This is how
Noel's first round was numbered.

Usage:
  python Publications/experiment_02/build_discrepancies.py LABELS.csv OUT.json \
      --models llama,mistral --rule any
"""

import argparse
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
FEATURES_CSV = HERE.parent / "experiment_01" / "results" / "features.csv"
MODELS = {
    "llama": "meta/llama-3.3-70b-instruct",
    "mistral": "mistralai/mistral-large-3-675b-instruct-2512",
    "nemotron": "nvidia/nemotron-3-ultra-550b-a55b",
}


def as_bool(v) -> bool:
    return str(v).strip().lower() in ("true", "t")


def text_or_none(v):
    return None if pd.isna(v) or str(v).strip() == "" else str(v)


def build(labels_csv: str, models: list[str], rule: str) -> list[dict]:
    f = pd.read_csv(FEATURES_CSV)
    h = pd.read_csv(labels_csv)
    ids = dict(zip(f.pdf_url, f.case_id))
    preds = f.set_index(["case_id", "feature", "model"])
    items = []
    for _, row in h.iterrows():
        cid = ids[row.link]
        for ft in sorted(f.feature.unique()):
            hv = as_bool(row[ft])
            rec = {"case_id": cid, "feature": ft,
                   "human": {"value": hv, "evidence": text_or_none(row[f"{ft}_evidence"]),
                             "notes": text_or_none(row.get("notes"))}}
            dis = []
            for m in models:
                p = preds.loc[(cid, ft, MODELS[m])]
                rec[m] = {"value": as_bool(p.predicted), "evidence": text_or_none(p.evidence)}
                if rec[m]["value"] != hv:
                    dis.append(m)
            if (rule == "any" and dis) or (rule == "all" and len(dis) == len(models)):
                rec["disagreeing_models"] = dis
                rec["id"] = f"D{len(items) + 1:02d}"
                items.append(rec)
    return items


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("labels")
    ap.add_argument("out")
    ap.add_argument("--models", default="llama,mistral")
    ap.add_argument("--rule", choices=["any", "all"], default="any")
    args = ap.parse_args()
    models = args.models.split(",")
    items = build(args.labels, models, args.rule)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(items, indent=1, ensure_ascii=False))
    counts = ", ".join(f"{m} {sum(m in i['disagreeing_models'] for i in items)}" for m in models)
    print(f"{len(items)} items ({counts}; all disagree {sum(len(i['disagreeing_models']) == len(models) for i in items)})")


if __name__ == "__main__":
    main()
