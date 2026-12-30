"""Appendix: how much do three identical Nemotron runs differ?

Run 1 is Nemotron's rows in experiment_01/results/features.csv (Dec 7, 2026).
Runs 2 and 3 are results/repeats/features_nemotron_run{2,3}.csv, made with
`extract_features.py --repeat N`: same prompt, temperature 0, same settings.

Reports, over the 330 labels (30 opinions x 11 features):
  - how many labels are identical in all three runs, and which ones change;
  - agreement and Cohen's kappa between each pair of runs, and Fleiss' kappa;
  - whether each run's agreement with the two coders changes;
  - how often the evidence quote is word-for-word the same.

Usage: python Publications/paper/nemotron_stability.py  (writes nemotron_stability.md)
"""
import sys
from itertools import combinations
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Publications" / "experiment_01"))
from score import FEATURE_NAMES, confusion, to_bool  # noqa: E402

E1 = ROOT / "Publications/experiment_01/results"
E2 = ROOT / "Publications/experiment_02/results"
MODEL = "nvidia/nemotron-3-ultra-550b-a55b"


def load_run(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df[df.model == MODEL].copy()
    df["error"] = df["error"].fillna("")
    if (df["error"] != "").any():
        bad = df.loc[df["error"] != "", "case_id"].unique()
        raise SystemExit(f"{path.name}: errors on {len(bad)} cases ({', '.join(bad)}); re-run it first.")
    df["v"] = df.predicted.map(to_bool)
    return df.set_index(["pdf_url", "feature"])[["case_id", "v", "evidence"]]


def human(path: Path) -> pd.Series:
    w = pd.read_csv(path).melt(id_vars="link", value_vars=FEATURE_NAMES, var_name="feature")
    w["v"] = w["value"].map(to_bool)
    return w.rename(columns={"link": "pdf_url"}).set_index(["pdf_url", "feature"])["v"]


def kappa(a: pd.Series, b: pd.Series) -> dict:
    c = confusion(pd.concat({"pred": a, "truth": b}, axis=1, join="inner").astype(bool))
    return {"agreement": c["accuracy"], "kappa": c["cohen_kappa"]}


def fleiss(votes: pd.DataFrame) -> float:
    """Fleiss' kappa for binary labels, every item rated by the same number of runs."""
    n = votes.shape[1]
    t = votes.sum(axis=1)
    p_i = (t * (t - 1) + (n - t) * (n - t - 1)) / (n * (n - 1))
    p = t.sum() / (n * len(votes))
    pe = p ** 2 + (1 - p) ** 2
    return round((p_i.mean() - pe) / (1 - pe), 3) if pe < 1 else 1.0


def main() -> None:
    runs = {1: load_run(E1 / "features.csv")}
    for n in (2, 3):
        runs[n] = load_run(E1 / "repeats" / f"features_nemotron_run{n}.csv")
    idx = runs[1].index
    votes = pd.DataFrame({f"run {n}": r.loc[idx, "v"].astype(int) for n, r in runs.items()})
    same = votes.nunique(axis=1) == 1
    quotes_same = pd.concat({n: r.loc[idx, "evidence"].fillna("").str.strip() for n, r in runs.items()},
                            axis=1).nunique(axis=1) == 1

    pair_rows = [{"pair": f"run {a} vs run {b}", **kappa(runs[a]["v"], runs[b]["v"])}
                 for a, b in combinations(runs, 2)]
    coders = {"Noel (adjudicated)": human(E2 / "labels.csv"),
              "Stephanie": human(E2 / "labels_stephanie.csv")}
    coder_rows = []
    for n, r in runs.items():
        row = {"run": n, "labels true": int(r["v"].sum())}
        for name, h in coders.items():
            k = kappa(r["v"], h)
            row[f"vs {name}: agreement"] = k["agreement"]
            row[f"vs {name}: kappa"] = k["kappa"]
        coder_rows.append(row)

    changed = votes[~same].copy().reset_index(drop=True)
    changed_idx = votes[~same].index
    changed.insert(0, "case", [runs[1].loc[i, "case_id"] for i in changed_idx])
    changed.insert(1, "feature", [i[1] for i in changed_idx])
    by_feature = changed.groupby("feature").size().reindex(FEATURE_NAMES, fill_value=0)

    def md(df: pd.DataFrame) -> str:
        cols = list(df.columns)
        out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
        out += ["| " + " | ".join(str(v) for v in r) + " |" for r in df.itertuples(index=False)]
        return "\n".join(out)

    parts = [
        "# Appendix: Nemotron run-to-run stability\n",
        "Three runs with identical prompt and settings (temperature 0, JSON mode). "
        "Run 1 is the main sweep; runs 2 and 3 were made with `extract_features.py --repeat N`.\n",
        f"- Labels identical in all three runs: **{int(same.sum())} of {len(same)}** "
        f"({same.mean():.1%}); opinions with at least one changed label: "
        f"{changed['case'].nunique()} of 30.",
        f"- Fleiss' kappa across the three runs: {fleiss(votes)}.",
        f"- Evidence quote word-for-word identical in all three runs: {int(quotes_same.sum())} of "
        f"{len(quotes_same)} ({quotes_same.mean():.1%}).\n",
        "## Between runs\n", md(pd.DataFrame(pair_rows)),
        "\n\n## Each run against the coders\n", md(pd.DataFrame(coder_rows)),
        "\n\n## Changed labels per feature\n", md(by_feature.rename("labels").reset_index()),
        "\n\n## Every changed label (1 = true)\n",
        md(changed.reset_index(drop=True)) if len(changed) else "None.",
    ]
    text = "\n".join(parts) + "\n"
    (Path(__file__).parent / "nemotron_stability.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
