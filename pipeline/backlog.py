"""Work through the classification and extraction backlog until the provider says stop.

Runs after the daily classify -> extract chain (see .github/workflows/backlog_nvidia.yml)
and never at the same time as it. The provider's daily limit is unknown, so:

  * Weekdays: classify, then extract, until a rate-limit response (429/402), the
    backlog is empty, or the time budget runs out. Hitting the rate limit is the
    expected way to stop and is not counted as an error.
  * Weekends: the same, but each stage is capped at the most opinions it got through
    on any weekday run that ended at the rate limit (no cap until one has).

Every run appends one row per stage to logs/backlog_nvidia.csv (counts, stop reason,
requests and tokens used), so over time the log shows what the real limit is.

Reads the same env vars as classify_free / extract (PROVIDER_API_KEY, PROVIDER_BASE_URL,
MODEL, MODEL_LABEL, Supabase), plus:
  BACKLOG_LOG          log path (default logs/backlog_nvidia.csv)
  BACKLOG_MINUTES      time budget for the whole run (default 300)
  EXTRACT_DATE_FROM    only extract cases filed on/after this date (default 2020-01-01)
  SUMMARY_FILE         combined summary for the email (default backlog_summary.txt)
"""

import csv
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.run_status import exit_code, stop_label

LOG_FIELDS = ["date", "weekday", "stage", "processed", "errors", "stop_reason", "requests",
              "prompt_tokens", "completion_tokens", "minutes", "cap", "model"]
DEFAULT_LIMIT = 1000  # more than either backlog holds; the rate limit or time budget stops first
STOP_AFTER = {"rate_limit", "provider_error", "time_budget"}


def read_log(path: str) -> list[dict]:
    try:
        with open(path, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def weekend_cap(rows: list[dict], stage: str) -> int | None:
    """Most opinions a stage got through on a weekday run that ended at the rate limit."""
    seen = [int(r["processed"]) + int(r["errors"]) for r in rows
            if r["stage"] == stage and r["stop_reason"] == "rate_limit"
            and r["weekday"] not in ("Sat", "Sun")]
    return max(seen) if seen else None


def append_log(path: str, row: dict) -> None:
    new = not os.path.exists(path)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def run_stage(stage: str, limit: int, summary_path: str) -> dict:
    stats: dict = {}
    if stage == "classify":
        from pipeline import classify_free
        os.environ["CLASSIFY_LIMIT"] = str(limit)
        os.environ["CLASSIFY_SUMMARY_FILE"] = summary_path
        os.environ.pop("DATE_FROM", None)
        os.environ.pop("DATE_TO", None)
        classify_free.run(stats=stats)
        stats["processed"] = stats.pop("classified")
    else:
        from pipeline import extract
        os.environ["SUMMARY_FILE"] = summary_path
        extract.run(limit=limit, provider="openai",
                    date_from=os.environ.get("EXTRACT_DATE_FROM", "2020-01-01"), stats=stats)
        stats["processed"] = stats.pop("extracted")
    return stats


def main() -> int:
    now = datetime.now(timezone.utc)
    weekday = now.strftime("%a")
    log_path = os.environ.get("BACKLOG_LOG", "logs/backlog_nvidia.csv")
    final_summary = os.environ.get("SUMMARY_FILE", "backlog_summary.txt")
    budget_min = float(os.environ.get("BACKLOG_MINUTES", "300"))
    os.environ["BACKLOG_MODE"] = "1"
    os.environ["RUN_DEADLINE_EPOCH"] = str(time.time() + budget_min * 60)

    history = read_log(log_path)
    weekend = weekday in ("Sat", "Sun")
    results, parts = [], []
    for stage in ("classify", "extract"):
        cap = weekend_cap(history, stage) if weekend else None
        if weekend and cap is None:
            note = "weekend, no cap yet (no weekday run has hit the rate limit)"
        elif weekend:
            note = f"weekend, capped at {cap} (most a weekday run did before the rate limit)"
        else:
            note = "weekday, runs until the rate limit or the time limit"
        print(f"=== Backlog {stage}: {note} ===", flush=True)
        t0 = time.time()
        part = f"backlog_{stage}_summary.txt"
        stats = run_stage(stage, cap if cap is not None else DEFAULT_LIMIT, part)
        row = {"date": now.strftime("%Y-%m-%d"), "weekday": weekday, "stage": stage,
               "processed": stats["processed"], "errors": stats["errors"],
               "stop_reason": stats["stop_reason"], "requests": stats["requests"],
               "prompt_tokens": stats["prompt_tokens"],
               "completion_tokens": stats["completion_tokens"],
               "minutes": round((time.time() - t0) / 60, 1),
               "cap": "" if cap is None else cap, "model": os.environ.get("MODEL_LABEL", "")}
        append_log(log_path, row)
        results.append(row)
        parts.append(f"--- {stage.capitalize()} details ({note}) ---\n" + Path(part).read_text())
        if stats["stop_reason"] in STOP_AFTER:
            parts.append(f"--- Extract skipped: classify stopped ({stop_label(stats['stop_reason'])}) ---\n"
                         if stage == "classify" else "")
            break

    processed = sum(int(r["processed"]) for r in results)
    errors = sum(int(r["errors"]) for r in results)
    lines = [f"Processed: {processed}  Errors: {errors}"]
    lines += [f"{r['stage'].capitalize()}: {r['processed']} done, {r['errors']} errors in "
              f"{r['minutes']} min ({r['requests']:,} model calls, "
              f"{int(r['prompt_tokens']) + int(r['completion_tokens']):,} tokens). "
              f"Stopped: {stop_label(r['stop_reason'])}" for r in results]
    Path(final_summary).write_text("\n".join(lines) + "\n\n" + "\n".join(parts))
    print("\n".join(lines))
    return exit_code(processed, errors)


if __name__ == "__main__":
    sys.exit(main())
