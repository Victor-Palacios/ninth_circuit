"""Decide whether a pipeline run actually worked.

The per-case loops in extract.py and classify_free.py catch every exception so
one bad PDF doesn't kill the batch. That also meant a dead model (e.g. NVIDIA's
410 "end of life") produced a run where every case errored, the script exited 0,
GitHub reported the job as "success", and the email showed a green check.

These helpers make that impossible: a run where nothing succeeded but something
errored is a failure (non-zero exit, red job, ❌ email), and a run with some
errors is flagged as partial (⚠️ email).
"""

# Provider errors that will hit every remaining case too, so there is no point
# continuing: rate limit / quota, bad key, model not found, model retired.
STOP_EARLY_ERRORS = (
    "Error code: 429", "Error code: 402", "429 Client Error", "402 Client Error",
    "Error code: 401", "Error code: 403", "Error code: 404", "Error code: 410",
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
