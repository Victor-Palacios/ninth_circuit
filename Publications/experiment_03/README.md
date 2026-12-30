# Experiment 3 — all fields per call vs. one field per call

**Question.** The case-field extraction currently asks for all 11 features in one LLM
call per opinion. Would asking for **one feature per call** extract more accurately, and
is any gain worth roughly 11× the input tokens?

Same 30 cases, same 11 feature definitions, and same human gold standard as Experiment 1
([`../experiment_02/results/labels.csv`](../experiment_02/results/labels.csv)).

## Result

Keep all fields in one call. None of the three models meets the decision rule below.

| Model | All fields | One field per call | Δ accuracy (95% CI) | Input tokens |
|---|---|---|---|---|
| Nemotron 3 Ultra | 0.928 | 0.938 | +0.010 (-0.008 to +0.028) | ×10.3 |
| MiniMax M3.1 Flash | 0.868 | 0.862 | -0.006 (-0.043 to +0.030) | ×10.2 |
| Nemotron 3.5 Bolt | 0.766 | 0.656 | -0.110 (-0.185 to -0.031) | ×10.2 |

For Ultra and MiniMax the difference is within noise. Bolt gets worse because it often returns
an empty `{}` when asked for one field. Full tables: [`results/summary.md`](results/summary.md).

## Design

| Held fixed (imported from `experiment_01/extract_features.py`) | Varied |
|---|---|
| Feature definitions, prompt preamble and rules wording | **`all`**: 1 call per case returns all 11 features (current) |
| PDF text extraction (PyMuPDF), `temperature=0`, JSON mode, `max_tokens` (see below) | **`per_field`**: 11 calls per case, 1 feature each (proposed) |
| Output per feature: boolean + verbatim evidence quote; Pydantic boolean validation | |

- In `all` mode, the prompt is byte-identical to Experiment 1's (asserted in code).
- **Models:** this tests whether one field per call helps strong and weak models differently.
  - `nvidia/nemotron-3-ultra-550b-a55b`: strongest, 550B total / 55B active parameters. Added
    2026-12-29. It is the production pipeline model and the only one here that reasons first.
  - `minimaxai/minimax-m3.1-flash`: strong, 428B total / 23B active.
  - `nvidia/nemotron-3.5-bolt-e4b`: weak, about 8B total / 4B effective.
- **Replaced models:** Experiment 1's models (`mistral-large-3`, `llama-3.3-70b`,
  `llama-3.1-8b`) were retired by NVIDIA in July/August 2026 (HTTP 410). On a probe case:
  - MiniMax: about 6 s per call, same answers as Mistral Large 4.
  - Nemotron Bolt: about 7 s per call, 5 of 11 features wrong.
  - Mistral Large 4 was excluded. It always reasons (can't be turned off), takes about
    190 s and 5k tokens per call, so the full sweep would take about 45 h.
- Because the models changed, the results **cannot be compared directly to Experiment 1's
  numbers**. The comparison is only between the two methods, within each model.
- **`max_tokens`:** 4096 for MiniMax and Bolt, 16384 for Ultra, whose reasoning counts toward
  the limit. It is only a ceiling: the longest replies were 790 tokens for MiniMax and Bolt
  and 5,166 for Ultra.
- **3 runs per arm** to measure run-to-run noise, since `temperature=0` on hosted
  endpoints isn't fully deterministic.
- **Interleaved:** both arms run per case in a deterministic shuffled order, so drift
  on the endpoint affects both equally. Experiment 1's `features.csv` is **not** reused
  as the control.
- **Size:** 3 models × 30 cases × (1 + 11 calls) × 3 runs = **3,240 calls**.

## Metrics

| | Metric |
|---|---|
| **Primary** | Δ pooled accuracy and Δ macro Cohen's κ (per_field − all). Macro κ covers the 9 features with ≥ 6 gold positives |
| Significance | Exact McNemar on paired (case, feature) decisions per run, plus a case-cluster bootstrap 95% CI pooled over runs |
| Reliability | Parse/API error rate per attempt, and calls still failed after 3 attempts |
| Hallucination | Share of predicted-true evidence quotes found verbatim in the PDF |
| Coherence | Cross-field contradictions (e.g. one-year bar without asylum), with the human gold as baseline |
| Cost | Prompt and completion tokens per case, wall-clock time per case |

**Scoring conventions:**
- A call that still fails after 3 attempts counts as **wrong** for every feature it
  should have produced. Unparseable output is a real cost of a method.
- `nexus_requirement_met` (1 positive) and `bars_one_year_deadline_missed` (0) are reported as raw TP/FP/FN counts only.
- An "always false" model scores 67.3% accuracy on this gold standard, so judge
  accuracy against that baseline.

## Decision rule (pre-registered)

Switch production extraction to one field per call **only if**, for at least the
strong model:

1. Δ accuracy ≥ +0.03 **and** its bootstrap 95% CI excludes 0,
2. the final failure rate is not worse than `all`, and
3. the ~11× input-token cost is acceptable at the scale of 6,000+ opinions (a human call).

Otherwise keep the current method. If gains are confined to a few hard features,
test a **hybrid** next: all-in-one for the easy features, separate calls for the hard ones.

## Files

| File | Purpose |
|---|---|
| `run_sweep.py` | Runs both arms; checkpointed and resumable. Writes `results/predictions.csv` and `results/calls_log.csv` |
| `analyze.py` | Scores against gold. Writes `metrics_by_feature.csv`, `metrics_by_arm.csv`, `comparison.csv`, `evidence.csv` and `summary.md` |
| `../../.github/workflows/experiment_03_sweep.yml` | Runs sweep → analyze → commit on GitHub Actions |

## Run

```bash
# smoke test: 1 case, 1 run (24 calls)
python3 Publications/experiment_03/run_sweep.py --cases 1 --runs 1
# inspect prompts and plan without calling any model
python3 Publications/experiment_03/run_sweep.py --dry-run
# full sweep (resumable: re-run to continue)
python3 Publications/experiment_03/run_sweep.py
python3 Publications/experiment_03/analyze.py --evidence
```

On GitHub: `workflow_dispatch` only works once the workflow file is on `main` (GitHub
requirement). After that, `--ref` runs this branch's code and commits results to it:

```bash
gh workflow run experiment_03_sweep.yml --ref experiment-03-per-field-vs-all-fields -f cases=1 -f runs=1   # smoke
gh workflow run experiment_03_sweep.yml --ref experiment-03-per-field-vs-all-fields                       # full
```

Requires `NVIDIA_API_KEY`.

## Limitations

- **Small sample:** 30 cases with a single human labeler, so only fairly large effects are
  detectable. Where both arms agree with each other but not with the gold, check
  the gold label by hand.
- **Labels were updated after the first scoring.** 7 gold labels changed in December 2026, 5 of
  them `credibility_finding` (3 → 8 positives), so it now counts toward macro κ/F1. All models
  are scored on the updated labels. No verdict changed.
- **Ultra ran four weeks after the other two** (Dec 29–30, some of it with the 3 runs in
  parallel), so compare latency between methods, not between models.
- **Only the 11 gold-labeled features are tested.** The production prompt in
  `pipeline/extract.py` also extracts fields with no gold labels (`country_of_origin`,
  `final_disposition`, race/religion/nationality grounds, etc.).
