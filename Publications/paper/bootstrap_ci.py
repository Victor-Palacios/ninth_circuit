"""Case-level bootstrap confidence intervals for the paper's agreement figures.

The 330 labels per rater are not independent (11 per case), so whole cases are
resampled: 30 cases drawn with replacement, 10,000 times. Reports the 95%
percentile interval for agreement and pooled Cohen's kappa for each pair, and for
the differences that the paper's claims rest on.

Usage: python Publications/paper/bootstrap_ci.py  (writes Publications/paper/bootstrap_ci.md)
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Publications" / "experiment_01"))
from score import FEATURE_NAMES, to_bool  # noqa: E402

E2 = ROOT / "Publications" / "experiment_02" / "results"
MODELS = {"meta/llama-3.3-70b-instruct": "Llama 3.3 70B",
          "mistralai/mistral-large-3-675b-instruct-2512": "Mistral Large 3",
          "nvidia/nemotron-3-ultra-550b-a55b": "Nemotron 3 Ultra"}
B, SEED = 10_000, 20261207


def wide(path):
    df = pd.read_csv(path).set_index("link")[FEATURE_NAMES]
    return df.apply(lambda c: c.map(to_bool)).astype(int)


raters = {"Noel (original)": wide(E2 / "labels_noel.csv"),
          "Noel (adjudicated)": wide(E2 / "labels.csv"),
          "Stephanie": wide(E2 / "labels_stephanie.csv")}
f = pd.read_csv(ROOT / "Publications/experiment_01/results/features.csv")
f["v"] = f.predicted.map(to_bool)
for m, name in MODELS.items():
    raters[name] = (f[f.model == m].pivot(index="pdf_url", columns="feature", values="v")
                    .reindex(index=raters["Stephanie"].index, columns=FEATURE_NAMES).astype(int))
links = list(raters["Stephanie"].index)
arr = {k: v.loc[links].to_numpy() for k, v in raters.items()}  # cases x features


def stats(a, b):
    a, b = a.ravel(), b.ravel()
    po = (a == b).mean()
    pa, pb = a.mean(), b.mean()
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe) if pe < 1 else 1.0


rng = np.random.default_rng(SEED)
idx = rng.integers(0, len(links), size=(B, len(links)))
G, S = "Noel (adjudicated)", "Stephanie"
pairs = [("Noel (original)", S), (G, S)] + [(m, h) for m in MODELS.values() for h in (G, S)]


def ci(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return f"{lo:.3f} to {hi:.3f}"


rows = []
boot = {}
for a, b in pairs:
    po, k = stats(arr[a], arr[b])
    bs = np.array([stats(arr[a][i], arr[b][i]) for i in idx])
    boot[(a, b)] = bs
    rows.append({"pair": f"{a} vs {b}", "agreement": round(po, 3), "agreement 95% CI": ci(bs[:, 0]),
                 "kappa": round(k, 3), "kappa 95% CI": ci(bs[:, 1])})
out = ["# Case-level bootstrap intervals\n",
       f"{B:,} resamples of the 30 cases (seed {SEED}). Pooled over all 11 features.\n",
       "| pair | agreement | 95% CI | pooled kappa | 95% CI |", "|---|---|---|---|---|"]
out += [f"| {r['pair']} | {r['agreement']} | {r['agreement 95% CI']} | {r['kappa']} | {r['kappa 95% CI']} |"
        for r in rows]


def diff(label, x, y, col=1):
    d = boot[x][:, col] - boot[y][:, col]
    obs = stats(arr[x[0]], arr[x[1]])[col] - stats(arr[y[0]], arr[y[1]])[col]
    share = (d > 0).mean()
    return f"| {label} | {obs:+.3f} | {ci(d)} | {share:.1%} |"


out += ["\n## Differences in pooled kappa\n",
        "Share > 0 is the fraction of resamples in which the first figure is higher.\n",
        "| comparison | difference | 95% CI | share > 0 |", "|---|---|---|---|"]
hh = (G, S)
for m in MODELS.values():
    out.append(diff(f"{m} vs Stephanie minus Noel vs Stephanie", (m, S), hh))
    out.append(diff(f"{m} vs Noel minus Noel vs Stephanie", (m, G), hh))
out.append(diff("Nemotron vs Noel minus Mistral vs Noel", ("Nemotron 3 Ultra", G), ("Mistral Large 3", G)))
out.append(diff("Nemotron vs Stephanie minus Mistral vs Stephanie", ("Nemotron 3 Ultra", S), ("Mistral Large 3", S)))
out.append(diff("Mistral vs Noel minus Llama vs Noel", ("Mistral Large 3", G), ("Llama 3.3 70B", G)))
out.append(diff("Mistral vs Stephanie minus Llama vs Stephanie", ("Mistral Large 3", S), ("Llama 3.3 70B", S)))
text = "\n".join(out) + "\n"
(Path(__file__).parent / "bootstrap_ci.md").write_text(text)
print(text)
