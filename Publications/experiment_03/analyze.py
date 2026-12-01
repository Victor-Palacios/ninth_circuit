"""Experiment 3 analysis — all fields per call vs. one field per call.

Reads
  results/predictions.csv, results/calls_log.csv     (from run_sweep.py)
  Publications/experiment_02/results/labels.csv      (human gold standard)

Writes
  results/metrics_by_feature.csv   (model, mode, run, feature) confusion + scores
  results/metrics_by_arm.csv       (model, mode, run) headline metrics
  results/comparison.csv           paired per_field − all differences per model
  results/evidence.csv             verbatim-evidence check per predicted-true row (--evidence)
  results/summary.md               human-readable report

Scoring conventions
  - A failed call (parse/API error after all attempts) counts as a WRONG answer for
    every feature it should have produced ("strict"). Unparseable output is a real
    cost of a method, and this keeps both arms on the same 330 decisions per run.
  - Headline agreement metric is macro Cohen's kappa over the features with at least
    MIN_POS gold positives. Features with fewer positives are reported as raw counts
    only — their kappa/F1 swing wildly on a single decision.
  - Significance: exact McNemar on paired (case, feature) decisions per run, plus a
    case-level cluster bootstrap (decisions from one opinion are correlated) for the
    95% CI of the pooled-over-runs difference.

Usage
  python3 Publications/experiment_03/analyze.py [--evidence] [--github-summary]
"""

from __future__ import annotations

import argparse
import math
import os
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

EXP_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXP_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "Publications" / "experiment_01"))

import score as exp1_score  # noqa: E402  (gold loading + confusion math from Experiment 1)

RESULTS = EXP_DIR / "results"
PRED_CSV = RESULTS / "predictions.csv"
LOG_CSV = RESULTS / "calls_log.csv"
PDF_CACHE = EXP_DIR / ".pdf_cache"

FEATURES = exp1_score.FEATURE_NAMES
MODES = ["all", "per_field"]
MIN_POS = 6          # min gold positives (of 30) for a feature to enter macro kappa/F1
N_BOOT = 2000
SEED = 20261130

# Decision rule (pre-registered in README.md).
MIN_ACC_GAIN = 0.03


# --------------------------------------------------------------------------- loading

def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if not PRED_CSV.exists():
        raise SystemExit(f"No predictions at {PRED_CSV}. Run run_sweep.py first.")
    df = pd.read_csv(PRED_CSV, keep_default_na=False)
    df["pred"] = df["predicted"].map(exp1_score.to_bool)
    for c in ("latency_ms", "prompt_tokens", "completion_tokens"):
        df[c] = pd.to_numeric(df[c], errors="coerce")

    gold = exp1_score.load_gold()
    if gold is None:
        raise SystemExit("Gold labels not found; Experiment 3 needs them.")
    gold = gold.copy()
    gold["truth"] = gold["truth"].astype(bool)

    log = pd.read_csv(LOG_CSV, keep_default_na=False) if LOG_CSV.exists() else pd.DataFrame()
    return df, gold, log


def score_frame(df: pd.DataFrame, gold: pd.DataFrame) -> pd.DataFrame:
    """Predictions joined to gold, with strict (failure = wrong) predictions."""
    m = df.merge(gold, left_on=["pdf_url", "feature"], right_on=["link", "feature"], how="inner")
    m["failed"] = (m["error"] != "") | m["pred"].isna()
    m["pred_strict"] = np.where(m["failed"], ~m["truth"], m["pred"].fillna(False)).astype(bool)
    m["correct"] = m["pred_strict"] == m["truth"]
    return m


# --------------------------------------------------------------------------- metrics

def kappa_f1(tp, fp, fn, tn):
    """Vectorised kappa and F1 from count arrays; NaN where undefined."""
    tp, fp, fn, tn = (np.asarray(x, dtype=float) for x in (tp, fp, fn, tn))
    n = tp + fp + fn + tn
    with np.errstate(divide="ignore", invalid="ignore"):
        po = (tp + tn) / n
        pp, pt = (tp + fp) / n, (tp + fn) / n
        pe = pp * pt + (1 - pp) * (1 - pt)
        kappa = np.where(1 - pe > 1e-12, (po - pe) / (1 - pe), np.nan)
        f1 = np.where(2 * tp + fp + fn > 0, 2 * tp / (2 * tp + fp + fn), np.nan)
    return kappa, f1


def by_feature(m: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (model, mode, run, feat), g in m.groupby(["model", "mode", "run", "feature"]):
        paired = g[["pred_strict", "truth"]].rename(columns={"pred_strict": "pred"})
        rows.append({"model": model, "mode": mode, "run": run, "feature": feat,
                     "failed": int(g["failed"].sum()), **exp1_score.confusion(paired)})
    return pd.DataFrame(rows)


def by_arm(feat_df: pd.DataFrame, eligible: list[str]) -> pd.DataFrame:
    rows = []
    for (model, mode, run), g in feat_df.groupby(["model", "mode", "run"]):
        tot = g[["n", "tp", "fp", "fn", "tn", "failed"]].sum()
        e = g[g["feature"].isin(eligible)]
        k, f = kappa_f1(e["tp"], e["fp"], e["fn"], e["tn"])
        rows.append({
            "model": model, "mode": mode, "run": run, "n": int(tot["n"]),
            "failed": int(tot["failed"]),
            "accuracy": round((tot["tp"] + tot["tn"]) / tot["n"], 3),
            "macro_kappa": round(float(np.nanmean(k)), 3),
            "macro_f1": round(float(np.nanmean(f)), 3),
            "fp": int(tot["fp"]), "fn": int(tot["fn"]),
            "pred_true_rate": round((tot["tp"] + tot["fp"]) / tot["n"], 3),
        })
    return pd.DataFrame(rows)


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value (binomial on discordant pairs)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, p)


def paired_tests(m: pd.DataFrame) -> pd.DataFrame:
    rows = []
    wide = m.pivot_table(index=["model", "run", "case_id", "feature"], columns="mode",
                         values="correct", aggfunc="first").dropna()
    for (model, run), g in wide.groupby(level=["model", "run"]):
        if not set(MODES) <= set(g.columns):
            continue
        b = int((g["all"] & ~g["per_field"]).sum())   # only all-in-one right
        c = int((~g["all"] & g["per_field"]).sum())   # only per-field right
        rows.append({"model": model, "run": run, "pairs": len(g),
                     "only_all_correct": b, "only_per_field_correct": c,
                     "mcnemar_p": round(mcnemar_exact(b, c), 4)})
    return pd.DataFrame(rows)


def bootstrap(m: pd.DataFrame, eligible: list[str]) -> pd.DataFrame:
    """Case-cluster bootstrap of per_field − all, pooled over runs, per model."""
    rng = np.random.default_rng(SEED)
    rows = []
    elig_idx = [FEATURES.index(f) for f in eligible]
    for model, g in m.groupby("model"):
        if set(g["mode"]) < set(MODES):
            continue
        # Only (run, case) cells present in BOTH arms, so the comparison is paired.
        both = g.groupby(["run", "case_id"])["mode"].nunique()
        keep = both[both == len(MODES)].index
        g = g.set_index(["run", "case_id"]).loc[keep].reset_index()
        cases = sorted(g["case_id"].unique())
        # counts[case, feature, mode, (tp, fp, fn, tn)] summed over runs
        C = np.zeros((len(cases), len(FEATURES), len(MODES), 4))
        ci = {c: i for i, c in enumerate(cases)}
        for r in g.itertuples():
            cell = (0 if r.truth else 1) if r.pred_strict else (2 if r.truth else 3)
            C[ci[r.case_id], FEATURES.index(r.feature), MODES.index(r.mode), cell] += 1

        def stats(S):  # S: [feature, mode, 4]
            tp, fp, fn, tn = (S[..., j] for j in range(4))
            acc = (tp + tn).sum(0) / S.sum((0, 2))
            k, f = kappa_f1(tp[elig_idx], fp[elig_idx], fn[elig_idx], tn[elig_idx])
            with np.errstate(invalid="ignore"):
                mk = np.nanmean(k, axis=0) if len(elig_idx) else np.full(len(MODES), np.nan)
                mf = np.nanmean(f, axis=0) if len(elig_idx) else np.full(len(MODES), np.nan)
            return acc, mk, mf

        point = stats(C.sum(0))
        boots = [stats(C[rng.integers(0, len(cases), len(cases))].sum(0)) for _ in range(N_BOOT)]
        for name, i in (("accuracy", 0), ("macro_kappa", 1), ("macro_f1", 2)):
            diffs = np.array([b[i][1] - b[i][0] for b in boots])
            lo, hi = np.nanpercentile(diffs, [2.5, 97.5])
            rows.append({"model": model, "metric": name,
                         "all": round(point[i][0], 3), "per_field": round(point[i][1], 3),
                         "diff": round(point[i][1] - point[i][0], 3),
                         "ci95_lo": round(lo, 3), "ci95_hi": round(hi, 3),
                         "runs": g["run"].nunique(), "cases": len(cases)})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- cost / health

def cost_table(df: pd.DataFrame, log: pd.DataFrame) -> pd.DataFrame:
    calls = df.drop_duplicates(["run", "case_id", "model", "mode", "call_group"])
    rows = []
    for (model, mode), g in calls.groupby(["model", "mode"]):
        n_case_runs = g.groupby(["run", "case_id"]).ngroups
        per_case_ms = g.groupby(["run", "case_id"])["latency_ms"].sum(min_count=1)
        row = {
            "model": model, "mode": mode, "calls": len(g),
            "prompt_tokens_per_case": int(g["prompt_tokens"].sum() / n_case_runs) if n_case_runs else 0,
            "completion_tokens_per_case": int(g["completion_tokens"].sum() / n_case_runs) if n_case_runs else 0,
            "mean_case_latency_s": round(per_case_ms.mean() / 1000, 1),
            "final_failed_calls": int((g["error"] != "").sum()),
        }
        if not log.empty:
            lg = log[(log["model"] == model) & (log["mode"] == mode)]
            row["attempts"] = len(lg)
            row["parse_error_rate"] = round((lg["error_type"] == "parse").mean(), 3) if len(lg) else 0.0
            row["api_error_rate"] = round((lg["error_type"] == "api").mean(), 3) if len(lg) else 0.0
        rows.append(row)
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- consistency

CONSISTENCY_RULES = {
    # The one-year bar only exists for asylum.
    "one_year_bar_without_asylum":
        lambda r: r["bars_one_year_deadline_missed"] and not r["asylum_requested"],
    # Nexus is an asylum / withholding element.
    "nexus_without_asylum_or_withholding":
        lambda r: r["nexus_requirement_met"] and not (r["asylum_requested"] or r["withholding_requested"]),
    # Protected grounds only matter for asylum / withholding (not CAT).
    "protected_ground_without_asylum_or_withholding":
        lambda r: (r["protected_ground_political_opinion"] or r["protected_ground_particular_social_group"])
        and not (r["asylum_requested"] or r["withholding_requested"]),
}


def consistency(m: pd.DataFrame, gold: pd.DataFrame) -> pd.DataFrame:
    ok = m[~m["failed"]]
    wide = ok.pivot_table(index=["model", "mode", "run", "case_id"], columns="feature",
                          values="pred", aggfunc="first")
    wide = wide.dropna(subset=[f for f in FEATURES if f in wide.columns])
    rows = []
    for (model, mode), g in wide.groupby(level=["model", "mode"]):
        row = {"source": f"{model} / {mode}", "case_runs": len(g)}
        for name, rule in CONSISTENCY_RULES.items():
            row[name] = int(g.apply(lambda r: bool(rule(r)), axis=1).sum())
        rows.append(row)
    gw = gold.pivot_table(index="link", columns="feature", values="truth", aggfunc="first")
    row = {"source": "human gold", "case_runs": len(gw)}
    for name, rule in CONSISTENCY_RULES.items():
        row[name] = int(gw.apply(lambda r: bool(rule(r)), axis=1).sum())
    rows.append(row)
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- evidence

def _alnum(s: str) -> str:
    """Lowercase alphanumerics only: survives PDF line breaks, hyphenation,
    curly quotes and whitespace differences."""
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"[^a-z0-9]", "", s)


def evidence_status(evidence: str, text_alnum: str, chunk: int = 30) -> str:
    ev = _alnum(evidence)
    if not ev or ev == _alnum("Not mentioned in the opinion."):
        return "missing"
    if ev in text_alnum:
        return "verbatim"
    chunks = [ev[i:i + chunk] for i in range(0, len(ev) - chunk + 1, chunk)] or [ev]
    hit = sum(c in text_alnum for c in chunks) / len(chunks)
    return "near" if hit >= 0.8 else "not_found"


def pdf_text(case_id: str, url: str) -> str:
    PDF_CACHE.mkdir(exist_ok=True)
    p = PDF_CACHE / f"{case_id}.txt"
    if p.exists():
        return p.read_text(encoding="utf-8")
    import extract_features as exp1  # needs pymupdf/requests; imported only for --evidence
    text = exp1.extract_pdf_text(url)
    p.write_text(text, encoding="utf-8")
    return text


def evidence_check(m: pd.DataFrame) -> pd.DataFrame:
    rows = m[~m["failed"] & m["pred_strict"]].copy()
    texts = {cid: _alnum(pdf_text(cid, url))
             for cid, url in rows[["case_id", "pdf_url"]].drop_duplicates().itertuples(index=False)}
    rows["evidence_status"] = [evidence_status(e, texts[c]) for e, c in zip(rows["evidence"], rows["case_id"])]
    return rows[["model", "mode", "run", "case_id", "feature", "truth", "evidence_status", "evidence"]]


# --------------------------------------------------------------------------- report

def mean_sd(arm: pd.DataFrame) -> pd.DataFrame:
    cols = ["accuracy", "accuracy_answered", "macro_kappa", "macro_f1", "fp", "fn",
            "failed", "pred_true_rate"]
    agg = arm.groupby(["model", "mode"])[cols].agg(["mean", "std"])
    out = pd.DataFrame(index=agg.index)
    for c in cols:
        mu, sd = agg[(c, "mean")], agg[(c, "std")].fillna(0)
        nd = 1 if c in ("fp", "fn", "failed") else 3
        out[c] = [f"{a:.{nd}f} ± {b:.{nd}f}" for a, b in zip(mu, sd)]
    out["runs"] = arm.groupby(["model", "mode"])["run"].nunique()
    return out.reset_index()


def verdict(boot: pd.DataFrame, cost: pd.DataFrame) -> list[str]:
    lines = []
    for model, g in boot.groupby("model"):
        acc = g[g["metric"] == "accuracy"].iloc[0]
        kap = g[g["metric"] == "macro_kappa"].iloc[0]
        c = cost[cost["model"] == model].set_index("mode")
        fail_ok = ("per_field" in c.index and "all" in c.index and
                   c.loc["per_field", "final_failed_calls"] / max(c.loc["per_field", "calls"], 1)
                   <= c.loc["all", "final_failed_calls"] / max(c.loc["all", "calls"], 1))
        acc_ok = acc["diff"] >= MIN_ACC_GAIN and acc["ci95_lo"] > 0
        tok = ""
        if "per_field" in c.index and "all" in c.index and c.loc["all", "prompt_tokens_per_case"]:
            tok = f"; input tokens ×{c.loc['per_field', 'prompt_tokens_per_case'] / c.loc['all', 'prompt_tokens_per_case']:.1f}"
        status = "MEETS" if (acc_ok and fail_ok) else "does NOT meet"
        lines.append(
            f"- **{model}**: {status} the accuracy/error criteria — Δaccuracy {acc['diff']:+.3f} "
            f"[{acc['ci95_lo']:+.3f}, {acc['ci95_hi']:+.3f}], Δmacro-κ {kap['diff']:+.3f} "
            f"[{kap['ci95_lo']:+.3f}, {kap['ci95_hi']:+.3f}]; failure rate not worse: "
            f"{'yes' if fail_ok else 'no'}{tok}.")
    return lines


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evidence", action="store_true", help="verbatim-evidence check (downloads PDFs)")
    ap.add_argument("--github-summary", action="store_true")
    args = ap.parse_args()

    df, gold, log = load()
    m = score_frame(df, gold)
    if m.empty:
        raise SystemExit("No predictions matched the gold labels.")

    gold_in = gold[gold["link"].isin(m["pdf_url"].unique())]
    pos = gold_in.groupby("feature")["truth"].sum().reindex(FEATURES).fillna(0).astype(int)
    eligible = [f for f in FEATURES if pos[f] >= MIN_POS]
    rare = [f for f in FEATURES if pos[f] < MIN_POS]

    feat_df = by_feature(m)
    arm = by_arm(feat_df, eligible)
    # Accuracy on answered decisions only: separates "wrong answer" from "no answer".
    answered = (m[~m["failed"]].groupby(["model", "mode", "run"])["correct"].mean()
                .round(3).rename("accuracy_answered").reset_index())
    arm = arm.merge(answered, on=["model", "mode", "run"], how="left")
    paired = paired_tests(m)
    boot = bootstrap(m, eligible)
    cost = cost_table(df, log)
    cons = consistency(m, gold_in)

    feat_df.to_csv(RESULTS / "metrics_by_feature.csv", index=False)
    arm.to_csv(RESULTS / "metrics_by_arm.csv", index=False)
    boot.to_csv(RESULTS / "comparison.csv", index=False)

    md = exp1_score.md_table
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    parts = [
        "# Experiment 3 — all fields per call vs. one field per call\n",
        f"- **Scored:** {now}\n- **Commit:** `{exp1_score.git_sha()}`\n"
        f"- **Cases:** {m['case_id'].nunique()}    **Models:** {m['model'].nunique()}    "
        f"**Runs:** {sorted(m['run'].unique().tolist())}\n"
        f"- **Macro κ/F1 features** (≥{MIN_POS} gold positives): {', '.join(eligible)}\n"
        f"- **Rare features** (raw counts only): "
        + ", ".join(f"{f} ({pos[f]})" for f in rare) + "\n"
        "- Failed calls count as wrong answers (strict).\n",
        "\n## Verdict vs. pre-registered decision rule\n\n"
        f"Adopt per-field only if Δaccuracy ≥ {MIN_ACC_GAIN:+.2f} with the 95% CI above 0, the "
        "failure rate is not worse, and the token multiplier is acceptable (human call).\n\n"
        + ("\n".join(verdict(boot, cost)) if not boot.empty else "_Need both modes to compare._") + "\n",
        "\n## Paired difference (per_field − all), pooled over runs, case-bootstrap 95% CI\n\n" + md(boot),
        "\n## Headline metrics per arm (mean ± sd over runs)\n\n" + md(mean_sd(arm)),
        "\n## Exact McNemar per run (paired case × feature decisions)\n\n" + md(paired),
        "\n## Cost and reliability\n\n" + md(cost),
        "\n## Cross-field consistency violations (count of case-runs)\n\n"
        "Per-field calls cannot see their other answers; this checks whether that produces "
        "contradictory combinations. The human-gold row is the baseline.\n\n" + md(cons),
    ]

    rare_tbl = (feat_df[feat_df["feature"].isin(rare)]
                .groupby(["model", "mode", "feature"])[["tp", "fp", "fn", "tn", "failed"]].sum()
                .reset_index())
    parts.append("\n## Rare features — raw counts summed over runs\n\n" + md(rare_tbl))

    per_feat = (feat_df.groupby(["model", "feature", "mode"])[["accuracy", "f1", "cohen_kappa"]]
                .mean().round(3).unstack("mode"))
    per_feat.columns = [f"{a}_{b}" for a, b in per_feat.columns]
    parts.append("\n## Per-feature (mean over runs; descriptive only, n=30)\n\n"
                 + md(per_feat.reset_index()))

    if args.evidence:
        ev = evidence_check(m)
        ev.to_csv(RESULTS / "evidence.csv", index=False)
        ev_tbl = (ev.groupby(["model", "mode"])["evidence_status"].value_counts(normalize=True)
                  .round(3).unstack(fill_value=0).reset_index())
        parts.append("\n## Evidence quotes on predicted-true answers\n\n"
                     "`verbatim` = exact match after normalising case/punctuation/whitespace; "
                     "`near` = ≥80% of 30-char chunks found; `not_found` = likely paraphrased "
                     "or fabricated.\n\n" + md(ev_tbl))

    report = "\n".join(parts)
    (RESULTS / "summary.md").write_text(report, encoding="utf-8")
    print(report)
    if args.github_summary and (p := os.environ.get("GITHUB_STEP_SUMMARY")):
        with open(p, "a", encoding="utf-8") as fh:
            fh.write(report + "\n")


if __name__ == "__main__":
    main()
