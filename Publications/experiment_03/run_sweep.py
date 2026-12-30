"""Experiment 3 — all fields per call vs. one field per call.

Runs the Experiment 1 extraction under two prompting strategies and nothing else
changed:

  mode=all        1 call per (case, model)   -> all 11 features   (current method)
  mode=per_field  11 calls per (case, model) -> 1 feature each    (proposed method)

Held fixed across both arms (imported from experiment_01/extract_features.py so
they cannot drift): feature definitions, prompt preamble + rules wording, PDF text
extraction, temperature=0, JSON mode, max_tokens, fence stripping, Pydantic
boolean validation. In mode=all the prompt is byte-identical to Experiment 1's
(asserted at import time).

Design
  - Arms are interleaved per case (mode order shuffled deterministically per
    case/model/run) so time-of-day drift on the hosted endpoint hits both equally.
  - Each arm is repeated --runs times to measure run-to-run noise.
  - Checkpointed per call: re-running resumes where it stopped. A call that keeps
    failing is given up after --max-attempts and stays an error in the output
    (analyze.py counts it as a wrong answer, so unparseable output is penalised).

Outputs (Publications/experiment_03/results/)
  predictions.csv  one row per (run, case, model, mode, feature):
      run, case_id, pdf_url, model, mode, call_group, feature, predicted, evidence,
      latency_ms, prompt_tokens, completion_tokens, error
      (latency/tokens are per *call*: in mode=all the same values repeat on all 11
      rows; dedupe on call_group before summing.)
  calls_log.csv    append-only log of every call attempt (incl. failures), used for
                   attempt counting and first-attempt parse-error rates.

Env
  NVIDIA_API_KEY — nvapi-... key

Usage
  python3 Publications/experiment_03/run_sweep.py                       # full sweep
  python3 Publications/experiment_03/run_sweep.py --cases 1 --runs 1    # smoke test
  python3 Publications/experiment_03/run_sweep.py --dry-run             # print prompts, no API
  python3 Publications/experiment_03/run_sweep.py --check-complete
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
from pydantic import BaseModel, ValidationError, create_model

EXP_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXP_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "Publications" / "experiment_01"))

import extract_features as exp1  # noqa: E402  (Experiment 1 = single source of truth)

RESULTS_DIR = EXP_DIR / "results"

# Experiment 1's models (mistral-large-3, llama-3.x) were retired by NVIDIA in Jul/Aug 2026.
# MiniMax and Bolt are non-reasoning models. Nemotron 3 Ultra (added Dec 2026, the
# production pipeline model) reasons before answering.
MODELS = [
    "minimaxai/minimax-m3.1-flash",   # strong: matched mistral-large-4 on a probe case, ~6 s/call
    "nvidia/nemotron-3.5-bolt-e4b",   # weak: small (~8B total, ~4B effective), ~7 s/call
    "nvidia/nemotron-3-ultra-550b-a55b",  # strongest: 550B total, 55B active; reasoning
]
MODES = ["all", "per_field"]
DEFAULT_RUNS = [1, 2, 3]
ALL_GROUP = "__all__"

PRED_COLUMNS = [
    "run", "case_id", "pdf_url", "model", "mode", "call_group", "feature",
    "predicted", "evidence", "latency_ms", "prompt_tokens", "completion_tokens", "error",
]
LOG_COLUMNS = [
    "ts", "run", "case_id", "model", "mode", "call_group",
    "latency_ms", "prompt_tokens", "completion_tokens", "error_type", "error",
]


# --------------------------------------------------------------------------- prompts

def build_prompt(features: list[tuple[str, str]]) -> str:
    """Experiment 1's prompt, parameterised by which features to ask for.

    The wording is deliberately left identical (including "For each feature below")
    so the number of features per call is the only thing that changes.
    """
    field_lines = [f"  - {name}: {defn}" for name, defn in features]
    feature_block = "\n".join(field_lines)

    schema_lines = []
    for name, _ in features:
        schema_lines.append(f'  "{name}": true | false,')
        schema_lines.append(f'  "{name}_evidence": "<verbatim quote from the opinion, or \'Not mentioned in the opinion.\' if false>",')
    schema_block = "\n".join(schema_lines).rstrip(",")

    return (
        "You are a legal document analyst reading a Ninth Circuit asylum-related opinion.\n\n"
        "For each feature below, return a JSON boolean (true if the feature is present\n"
        "or applicable in the opinion, false if absent or not addressed) and a one-sentence\n"
        "verbatim evidence quote from the opinion. If false, the evidence value MUST be\n"
        "exactly the string \"Not mentioned in the opinion.\"\n\n"
        "FEATURES:\n"
        f"{feature_block}\n\n"
        f"Return ONLY a JSON object with exactly these {len(features) * 2} keys and no other text:\n"
        "{\n"
        f"{schema_block}\n"
        "}\n\n"
        "RULES:\n"
        "- Each feature field MUST be a JSON boolean (true or false).\n"
        "- Never return null. Never return strings for the boolean fields.\n"
        "- Quote evidence verbatim from the opinion. Do not paraphrase."
    )


def build_schema(features: list[tuple[str, str]]) -> type[BaseModel]:
    fields: dict[str, tuple] = {}
    for name, _ in features:
        fields[name] = (bool, ...)
        fields[f"{name}_evidence"] = (str, "")
    return create_model("FeatureResult", **fields)  # type: ignore[call-overload]


FEATURE_DEFS = dict(exp1.FEATURES)


def group_features(group: str) -> list[tuple[str, str]]:
    return list(exp1.FEATURES) if group == ALL_GROUP else [(group, FEATURE_DEFS[group])]


def groups_for(mode: str) -> list[str]:
    return [ALL_GROUP] if mode == "all" else list(exp1.FEATURE_NAMES)


PROMPTS = {g: build_prompt(group_features(g)) for g in [ALL_GROUP, *exp1.FEATURE_NAMES]}
SCHEMAS = {g: build_schema(group_features(g)) for g in PROMPTS}

# Guard: the control arm must be exactly what Experiment 1 sent.
assert PROMPTS[ALL_GROUP] == exp1.PROMPT, "mode=all prompt drifted from Experiment 1"


# --------------------------------------------------------------------------- API

def call_api(client, model: str, group: str, pdf_text: str, retries: int = 5):
    """One logical call. Retries only on rate limits / transient server errors
    (identically for both arms); returns (content, usage, latency_ms of the
    successful attempt)."""
    from openai import APIConnectionError, APITimeoutError, InternalServerError, RateLimitError

    delay = 10.0
    for attempt in range(retries + 1):
        t0 = time.perf_counter()
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": f"{PROMPTS[group]}\n\nOPINION:\n{pdf_text}"}],
                temperature=0,
                response_format={"type": "json_object"},
                # A ceiling only, matching Experiment 1. Raised from 4096 for Nemotron 3
                # Ultra, whose reasoning counts toward it. MiniMax and Bolt never exceeded
                # 790 completion tokens, so their earlier results are unaffected.
                max_tokens=16384,
            )
            lat = int((time.perf_counter() - t0) * 1000)
            return resp.choices[0].message.content or "", resp.usage, lat
        except (RateLimitError, InternalServerError, APIConnectionError, APITimeoutError) as e:
            if attempt == retries:
                raise
            print(f"    transient {type(e).__name__}; sleeping {delay:.0f}s")
            time.sleep(delay)
            delay = min(delay * 2, 120)
    raise RuntimeError("unreachable")


def parse(group: str, content: str) -> BaseModel:
    data = json.loads(exp1.strip_fences(content))
    return SCHEMAS[group].model_validate(data)


# --------------------------------------------------------------------------- state

class Store:
    """predictions.csv (latest result per call) + calls_log.csv (every attempt)."""

    def __init__(self, out_dir: Path):
        self.pred_csv = out_dir / "predictions.csv"
        self.log_csv = out_dir / "calls_log.csv"
        out_dir.mkdir(parents=True, exist_ok=True)
        self.rows: list[dict] = []
        if self.pred_csv.exists():
            df = pd.read_csv(self.pred_csv, keep_default_na=False)
            self.rows = df.to_dict("records")
        self.attempts: dict[tuple, int] = {}
        if self.log_csv.exists():
            log = pd.read_csv(self.log_csv, keep_default_na=False)
            for k, n in log.groupby(["run", "case_id", "model", "mode", "call_group"]).size().items():
                self.attempts[(int(k[0]), *k[1:])] = int(n)

    @staticmethod
    def key(r: dict) -> tuple:
        return (int(r["run"]), r["case_id"], r["model"], r["mode"], r["call_group"])

    def succeeded(self) -> set[tuple]:
        return {self.key(r) for r in self.rows if str(r["error"]) == ""}

    def finished(self, max_attempts: int) -> set[tuple]:
        """Calls that need no further work: succeeded, or out of attempts."""
        gave_up = {k for k, n in self.attempts.items() if n >= max_attempts}
        return self.succeeded() | gave_up

    def record(self, call_key: tuple, pdf_url: str, result: BaseModel | None,
               latency_ms, usage, err: str) -> None:
        run, cid, model, mode, group = call_key
        pt = getattr(usage, "prompt_tokens", None) if usage else None
        ct = getattr(usage, "completion_tokens", None) if usage else None

        # append to log
        err_type = "" if not err else err.split(":", 1)[0]
        log_row = dict(ts=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       run=run, case_id=cid, model=model, mode=mode, call_group=group,
                       latency_ms=latency_ms, prompt_tokens=pt, completion_tokens=ct,
                       error_type=err_type, error=err[:500])
        pd.DataFrame([log_row], columns=LOG_COLUMNS).to_csv(
            self.log_csv, mode="a", header=not self.log_csv.exists(), index=False)
        self.attempts[call_key] = self.attempts.get(call_key, 0) + 1

        # replace this call's rows in predictions
        self.rows = [r for r in self.rows if self.key(r) != call_key]
        data = result.model_dump() if result is not None else {}
        for feat, _ in group_features(group):
            self.rows.append(dict(
                run=run, case_id=cid, pdf_url=pdf_url, model=model, mode=mode,
                call_group=group, feature=feat,
                predicted=data.get(feat, "") if result is not None else "",
                evidence=(data.get(f"{feat}_evidence", "") or "") if result is not None else "",
                latency_ms=latency_ms, prompt_tokens=pt, completion_tokens=ct, error=err[:500],
            ))
        self.flush()

    def flush(self) -> None:
        df = pd.DataFrame(self.rows, columns=PRED_COLUMNS)
        df = df.sort_values(["run", "model", "case_id", "mode", "call_group", "feature"])
        tmp = self.pred_csv.with_suffix(".csv.tmp")
        df.to_csv(tmp, index=False)
        tmp.replace(self.pred_csv)


def load_cases(limit: int | None) -> list[dict]:
    cases = pd.read_csv(exp1.SAMPLE_CSV)[["link"]].to_dict("records")
    cases = cases[:limit] if limit else cases
    return [{"case_id": exp1.case_id_from_url(c["link"]), "link": c["link"]} for c in cases]


def plan(cases, models, modes, runs) -> list[tuple]:
    """Every call a complete sweep needs, in execution order."""
    keys = []
    for run in runs:
        for c in cases:
            for model in models:
                order = list(modes)
                random.Random(f"{run}|{c['case_id']}|{model}").shuffle(order)
                for mode in order:
                    for g in groups_for(mode):
                        keys.append((run, c["case_id"], model, mode, g))
    return keys


# --------------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description="Experiment 3 sweep: all-fields vs per-field.")
    ap.add_argument("--runs", type=int, nargs="+", default=DEFAULT_RUNS)
    ap.add_argument("--models", nargs="+", default=MODELS)
    ap.add_argument("--modes", nargs="+", default=MODES, choices=MODES)
    ap.add_argument("--cases", type=int, default=None, help="only the first N cases (smoke test)")
    ap.add_argument("--max-attempts", type=int, default=3)
    ap.add_argument("--sleep", type=float, default=1.2, help="seconds between calls (rate limit)")
    ap.add_argument("--out-dir", type=Path, default=RESULTS_DIR)
    ap.add_argument("--dry-run", action="store_true", help="print the prompts and call plan; no API calls")
    ap.add_argument("--check-complete", action="store_true",
                    help="print complete=true|false (and write to $GITHUB_OUTPUT); no API calls")
    args = ap.parse_args()

    cases = load_cases(args.cases)
    keys = plan(cases, args.models, args.modes, args.runs)
    store = Store(args.out_dir)
    finished = store.finished(args.max_attempts)
    pending = [k for k in keys if k not in finished]

    if args.check_complete:
        flag = "true" if not pending else "false"
        print(f"complete={flag}  ({len(keys) - len(pending)}/{len(keys)} calls finished)")
        if gh_out := os.environ.get("GITHUB_OUTPUT"):
            with open(gh_out, "a", encoding="utf-8") as fh:
                fh.write(f"complete={flag}\n")
        return

    if args.dry_run:
        print("=== mode=all prompt (identical to Experiment 1) ===\n" + PROMPTS[ALL_GROUP])
        g = exp1.FEATURE_NAMES[0]
        print(f"\n=== mode=per_field prompt, e.g. {g} ===\n" + PROMPTS[g])
        print(f"\nPlan: {len(keys)} calls ({len(pending)} pending) over {len(cases)} cases, "
              f"models={args.models}, modes={args.modes}, runs={args.runs}")
        return

    api_key = os.environ.get("NVIDIA_API_KEY")
    if not api_key:
        raise SystemExit("NVIDIA_API_KEY is not set.")
    from openai import OpenAI
    client = OpenAI(base_url=exp1.NVIDIA_BASE_URL, api_key=api_key, timeout=900)

    print(f"{len(keys)} calls planned, {len(pending)} pending "
          f"({len(cases)} cases x {len(args.models)} models x runs {args.runs})")

    links = {c["case_id"]: c["link"] for c in cases}
    pdf_cache: dict[str, str] = {}
    for i, k in enumerate(pending, 1):
        run, cid, model, mode, group = k
        url = links[cid]
        tag = f"[{i}/{len(pending)}] run{run} {cid} {model.split('/')[-1]} {mode}:{group}"
        try:
            if url not in pdf_cache:
                pdf_cache[url] = exp1.extract_pdf_text(url)
        except Exception as e:
            print(f"{tag} -> PDF ERROR {e}")
            store.record(k, url, None, None, None, f"pdf_download: {e}")
            continue

        result, usage, lat, err = None, None, None, ""
        try:
            content, usage, lat = call_api(client, model, group, pdf_cache[url])
            result = parse(group, content)
        except (json.JSONDecodeError, ValidationError) as e:
            err = f"parse: {type(e).__name__}: {e}"
        except Exception as e:
            err = f"api: {type(e).__name__}: {e}"

        if result is not None:
            trues = sum(bool(v) for f, v in result.model_dump().items() if not f.endswith("_evidence"))
            print(f"{tag} -> {trues} true ({lat} ms)")
        else:
            print(f"{tag} -> ERROR {err[:100]}")
        store.record(k, url, result, lat, usage, err)
        time.sleep(args.sleep)

    remaining = [k for k in keys if k not in store.finished(args.max_attempts)]
    failed = [k for k in keys if k in store.finished(args.max_attempts) and k not in store.succeeded()]
    print(f"\nDone. {len(keys) - len(remaining)}/{len(keys)} calls finished; "
          f"{len(failed)} gave up after {args.max_attempts} attempts; {len(remaining)} still pending.")


if __name__ == "__main__":
    main()
