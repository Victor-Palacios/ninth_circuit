"""Compare the human labelers with each other and with the Experiment 1 models.

Raters
  Noel                  results/labels_noel.csv (his original labels)
  Noel (adjudicated)    results/labels.csv      (Noel after the Dec 2026 follow-up;
                                                 the gold standard score.py uses)
  Stephanie             results/labels_stephanie.csv
  each model            ../experiment_01/results/features.csv (error-free calls only)

For every pair it reports the share of the 330 cells (30 cases x 11 features) on
which they agree, Cohen's kappa over all cells pooled, and the mean of the
per-feature kappas. "Consensus" is the set of cells where adjudicated Noel and
Stephanie give the same answer; each model is also scored on those alone.

Writes
  results/annotator_comparison.md      tables
  results/annotator_agreement.csv      per (pair, feature) scores
  results/annotator_disagreements.csv  every cell where Noel (adjudicated) and
                                       Stephanie differ, with each model's answer

Usage: python Publications/experiment_02/compare_annotators.py
"""

import sys
from itertools import combinations
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
sys.path.insert(0, str(HERE.parent / "experiment_01"))
from score import FEATURE_NAMES, confusion, to_bool  # noqa: E402

FEATURES_CSV = HERE.parent / "experiment_01" / "results" / "features.csv"
HUMANS = {"Noel": "labels_noel.csv", "Noel (adjudicated)": "labels.csv",
          "Stephanie": "labels_stephanie.csv"}
MODEL_NAMES = {
    "mistralai/mistral-large-3-675b-instruct-2512": "Mistral Large 3",
    "meta/llama-3.3-70b-instruct": "Llama 3.3 70B",
    "nvidia/nemotron-3-ultra-550b-a55b": "Nemotron 3 Ultra",
}
GOLD, SECOND = "Noel (adjudicated)", "Stephanie"


def human_labels(path: Path) -> pd.DataFrame:
    wide = pd.read_csv(path)
    long = wide.melt(id_vars=["link"], value_vars=FEATURE_NAMES, var_name="feature", value_name="v")
    long["v"] = long["v"].map(to_bool)
    return long.dropna(subset=["v"]).set_index(["link", "feature"])["v"]


def model_labels() -> dict[str, pd.Series]:
    df = pd.read_csv(FEATURES_CSV)
    df = df[df["error"].fillna("") == ""].copy()
    df["v"] = df["predicted"].map(to_bool)
    df = df.dropna(subset=["v"])
    out = {}
    for model, grp in df.groupby("model"):
        name = MODEL_NAMES.get(model, model)
        out[name] = grp.rename(columns={"pdf_url": "link"}).set_index(["link", "feature"])["v"]
    return out


def score_pair(a: pd.Series, b: pd.Series) -> tuple[dict, pd.DataFrame]:
    paired = pd.concat({"pred": a, "truth": b}, axis=1, join="inner").astype(bool)
    per_feature = []
    for feature in FEATURE_NAMES:
        grp = paired.xs(feature, level="feature", drop_level=False)
        if len(grp):
            per_feature.append({"feature": feature, **confusion(grp)})
    per_feature = pd.DataFrame(per_feature)
    pooled = confusion(paired)
    overall = {"cells": pooled["n"], "agreement": pooled["accuracy"],
               "pooled_kappa": pooled["cohen_kappa"],
               "macro_kappa": round(per_feature["cohen_kappa"].mean(), 3)}
    return overall, per_feature


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in r) + " |")
    return "\n".join(lines)


def main() -> None:
    raters = {name: human_labels(RESULTS / f) for name, f in HUMANS.items()}
    models = model_labels()
    raters.update(models)
    consensus_mask = (raters[GOLD] == raters[SECOND].reindex(raters[GOLD].index))
    consensus = raters[GOLD][consensus_mask]

    pairs = [("Noel", "Stephanie"), (GOLD, SECOND)]
    pairs += [(m, ref) for m in models for ref in (GOLD, SECOND)]
    pairs += list(combinations(models, 2))
    overall_rows, feature_rows = [], []
    for a, b in pairs:
        overall, per_feature = score_pair(raters[a], raters[b])
        overall_rows.append({"rater": a, "compared with": b, **overall})
        per_feature.insert(0, "pair", f"{a} vs {b}")
        feature_rows.append(per_feature)
    for m in models:
        overall, per_feature = score_pair(raters[m], consensus)
        overall_rows.append({"rater": m, "compared with": "Consensus (both humans agree)", **overall})
        per_feature.insert(0, "pair", f"{m} vs Consensus")
        feature_rows.append(per_feature)
    overall = pd.DataFrame(overall_rows)
    agreement = pd.concat(feature_rows, ignore_index=True)
    agreement.to_csv(RESULTS / "annotator_agreement.csv", index=False)

    # Per-feature kappa: humans with each other, and each model against each human.
    kappa = pd.DataFrame({"feature": FEATURE_NAMES})
    for pair in [f"{GOLD} vs {SECOND}"] + [f"{m} vs {ref}" for m in models for ref in (GOLD, SECOND)]:
        sub = agreement[agreement["pair"] == pair].set_index("feature")["cohen_kappa"]
        kappa[pair.replace(" (adjudicated)", "*")] = kappa["feature"].map(sub)

    # How often each rater says "true", per feature.
    prevalence = pd.DataFrame({"feature": FEATURE_NAMES})
    for name in [GOLD, SECOND, *models]:
        s = raters[name]
        prevalence[name] = [int(s.xs(f, level="feature").sum()) for f in FEATURE_NAMES]

    # Cells where the two humans differ, with every model's answer.
    diff_idx = consensus_mask[~consensus_mask].index
    dis = pd.DataFrame(index=diff_idx).reset_index()
    for name in [GOLD, SECOND, *models]:
        dis[name] = [raters[name].get(k) for k in diff_idx]
    dis["case"] = dis["link"].str.rsplit("/", n=1).str[-1].str.removesuffix(".pdf")
    votes = dis[list(models)]
    dis["models_side"] = "split"
    dis.loc[votes.eq(dis[GOLD], axis=0).all(axis=1), "models_side"] = "Noel"
    dis.loc[votes.eq(dis[SECOND], axis=0).all(axis=1), "models_side"] = "Stephanie"
    dis = dis[["case", "feature", GOLD, SECOND, *models, "models_side", "link"]].sort_values(
        ["models_side", "feature", "case"])
    dis.to_csv(RESULTS / "annotator_disagreements.csv", index=False)
    sides = {}
    for m in models:
        col = dis[m]
        sides[m] = (f"with Noel {int((col == dis[GOLD]).sum())}, "
                    f"with Stephanie {int((col == dis[SECOND]).sum())}, "
                    f"no answer {int(col.isna().sum())}")

    by_feature = dis.groupby("feature").size().reindex(FEATURE_NAMES, fill_value=0)
    n_cells = int(consensus_mask.size)
    parts = [
        "# Human labelers vs each other vs the models\n",
        "Generated by `compare_annotators.py`. 30 cases x 11 features = 330 cells. "
        "*Agreement* is the share of cells with the same answer; *pooled kappa* is Cohen's "
        "kappa over all cells together; *macro kappa* is the mean of the 11 per-feature "
        "kappas. Kappa is unstable for rare features: with only 1-4 true cases (the one-year "
        "bar, nexus) one cell can move it between 0 and 1, so read those two by agreement. "
        "Noel (adjudicated) is Noel after the December 2026 follow-up and is the gold "
        "standard `score.py` uses.\n",
        "## Overall\n", md(overall),
        f"\n\n## Where the humans disagree\n\nNoel (adjudicated) and Stephanie differ on "
        f"{len(dis)} of {n_cells} cells. Per feature:\n",
        md(by_feature.rename("cells").reset_index()),
        "\n\nOn those cells, which human each model sided with:\n",
        "\n".join(f"- **{m}**: {s}" for m, s in sides.items()),
        f"\n\nEvery model sides with Noel on {int((dis['models_side'] == 'Noel').sum())} cells, "
        f"with Stephanie on {int((dis['models_side'] == 'Stephanie').sum())}, and the models "
        f"split on {int((dis['models_side'] == 'split').sum())}. Every cell is listed in "
        "`annotator_disagreements.csv` (column `models_side`); the cells where every model "
        "sides with Stephanie are the first candidates for another adjudication round.\n",
        "## Cohen's kappa per feature\n\n`*` = Noel (adjudicated).\n", md(kappa),
        "\n\n## Cases marked true, per feature (out of 30)\n", md(prevalence),
        "\n\n## Caveat\n\nNoel's adjudication reviewed only labels where the models disagreed "
        "with him, before Stephanie labeled and before Nemotron ran. That makes the adjudicated "
        "labels lean slightly toward the models that were reviewed (Mistral and Llama). "
        "Stephanie's labels are fully independent of every model.\n",
    ]
    (RESULTS / "annotator_comparison.md").write_text("\n".join(parts))
    print("\n".join(parts))


if __name__ == "__main__":
    main()
