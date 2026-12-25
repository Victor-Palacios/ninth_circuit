"""Decide whether a pipeline run actually worked.

The per-case loops in extract.py and classify_free.py catch every exception so
one bad PDF doesn't kill the batch. That also meant a dead model (e.g. NVIDIA's
410 "end of life") produced a run where every case errored, the script exited 0,
GitHub reported the job as "success", and the email showed a green check.

These helpers make that impossible: a run where nothing succeeded but something
errored is a failure (non-zero exit, red job, ❌ email), and a run with some
errors is flagged as partial (⚠️ email).
"""

import os
import re
import time
from datetime import datetime, timedelta, timezone

# Provider errors that will hit every remaining case too, so there is no point
# continuing: rate limit / quota, bad key, model not found, model retired, or
# NVIDIA's hosted model being down (a 400 "DEGRADED function cannot be
# invoked", e.g. Dec 19, 2026).
NVIDIA_DOWN = "DEGRADED function cannot be invoked"
# A 404 "Function '...': Not found for account" (from Dec 24, 2026): the model is
# still listed but NVIDIA no longer routes this account's calls to it. Widely
# reported on NVIDIA's forums; not fixable from here.
NVIDIA_NO_ACCESS = "Not found for account"
STOP_EARLY_ERRORS = (
    "Error code: 429", "Error code: 402", "429 Client Error", "402 Client Error",
    "Error code: 401", "Error code: 403", "Error code: 404", "Error code: 410",
    NVIDIA_DOWN,
)


def should_stop_early(err: str) -> bool:
    return any(code in err for code in STOP_EARLY_ERRORS)


def run_outcome(processed: int, errors: int) -> str:
    """Return "success", "partial" or "failure" for a batch run."""
    if errors and processed == 0:
        return "failure"
    if errors:
        return "partial"
    return "success"


def exit_code(processed: int, errors: int) -> int:
    """Process exit code for a batch run: non-zero only when nothing succeeded."""
    return 1 if run_outcome(processed, errors) == "failure" else 0


# --- Backlog support -------------------------------------------------------
# The backlog job runs until the provider rate-limits it. In that mode a
# rate-limit response is the expected way to stop, not an error.

RATE_LIMIT_ERRORS = ("Error code: 429", "Error code: 402", "429 Client Error", "402 Client Error")

USAGE = {"requests": 0, "prompt_tokens": 0, "completion_tokens": 0}


# Plain-language versions of the stop reasons, for emails. The short codes stay
# in stats and logs/backlog_nvidia.csv.
STOP_LABELS = {
    "backlog_empty": "nothing left to do",
    "limit_reached": "reached its case limit (more are waiting)",
    "time_budget": "time limit reached (the rest will be picked up by a later run)",
    "rate_limit": "NVIDIA rate limit reached",
    "provider_error": "provider error that affects every case (the cases stay pending; "
                      "the next run retries them)",
}


def stop_label(reason: str, detail: str = "") -> str:
    if reason == "provider_error" and NVIDIA_NO_ACCESS in detail:
        return ("NVIDIA's hosted model refuses calls from this account (404 \"function not "
                "found for account\", a problem on NVIDIA's side). Nothing is lost: the cases "
                "stay pending and run once NVIDIA restores access or the model is changed.")
    if reason == "provider_error" and NVIDIA_DOWN in detail:
        return ("NVIDIA's hosted model is temporarily down (an outage on NVIDIA's side). "
                "Nothing is lost: the cases stay pending and the next run retries them.")
    label = STOP_LABELS.get(reason, reason)
    return f"{label} — {detail}" if detail else label


def usage_line(used: dict) -> str:
    return (f"Model calls: {used['requests']:,}  Tokens: {used['prompt_tokens']:,} in / "
            f"{used['completion_tokens']:,} out")


def is_rate_limited(err: str) -> bool:
    return any(code in err for code in RATE_LIMIT_ERRORS)


def backlog_mode() -> bool:
    return os.environ.get("BACKLOG_MODE") == "1"


_STARTED = time.time()


def deadline_passed() -> bool:
    """True once the run's time budget is used up.

    RUN_DEADLINE_EPOCH (set by the backlog job) is an absolute deadline;
    RUN_TIME_BUDGET_MINUTES (set by the daily jobs) counts from process start.
    Either way the loops stop before starting another opinion, so a job ends
    on its own instead of being killed at its timeout.
    """
    deadline = os.environ.get("RUN_DEADLINE_EPOCH")
    if deadline:
        return time.time() >= float(deadline)
    budget = os.environ.get("RUN_TIME_BUDGET_MINUTES")
    return bool(budget) and time.time() >= _STARTED + float(budget) * 60


def record_usage(response) -> None:
    """Accumulate request and token counts from an OpenAI-compatible response."""
    USAGE["requests"] += 1
    usage = getattr(response, "usage", None)
    if usage is not None:
        for key in ("prompt_tokens", "completion_tokens"):
            value = getattr(usage, key, 0)
            if isinstance(value, int):  # some providers omit or null these
                USAGE[key] += value


def resolve_date(value: str | None) -> str | None:
    """Turn a relative date like "-7d" (7 days ago, UTC) into YYYY-MM-DD.

    Lets a workflow say "opinions filed in the last week" without computing
    the date itself. Absolute dates and None pass through unchanged.
    """
    if value and re.fullmatch(r"-\d+d", value.strip()):
        days = int(value.strip()[1:-1])
        return (datetime.now(timezone.utc).date() - timedelta(days=days)).isoformat()
    return value or None
