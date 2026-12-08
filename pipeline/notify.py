"""Send an email notification after a pipeline run (via Gmail SMTP).

Usage: python pipeline/notify.py <subject_label>
  subject_label: human-readable provider label, e.g. "HuggingFace (Llama 2020)"

Reads env vars:
  JOB_STATUS          — success or failure (GitHub's job.status)
  RUN_URL             — GitHub Actions run URL
  GMAIL_USER          — sending Gmail address
  GMAIL_APP_PASSWORD  — Gmail App Password
  JOB_TYPE            — prefix for subject line (default: "Classify")
  SUMMARY_FILE        — path to summary file (default: classify_summary.txt)
  LINKS_HEADING       — heading for the linked cases (default: "Asylum cases")

The status shown is not taken from JOB_STATUS alone: the summary's counts are
checked too, so a run where every case errored is reported as a failure (❌)
and a run with some errors as partial (⚠️), even if the job itself exited 0.
"""

import html
import os
import re
import sys

try:  # works whether run as `python pipeline/notify.py` or `python -m pipeline.notify`
    from pipeline.run_status import run_outcome
except ModuleNotFoundError:
    from run_status import run_outcome

ICONS = {"success": "✅", "partial": "⚠️", "failure": "❌"}


def resolve_status(job_status: str, summary: str) -> str:
    """Combine GitHub's job status with the run's own counts from its summary."""
    if job_status != "success":
        return "failure"
    processed = re.search(r"(?:Processed|Extracted|Classified):?\s*(\d+)", summary)
    errors = re.search(r"Errors:\s*(\d+)", summary)
    if not processed or not errors:
        return job_status
    return run_outcome(int(processed.group(1)), int(errors.group(1)))


def parse_summary(text: str) -> tuple[str, list[str]]:
    """Split a summary file into (summary text, successfully processed case links).

    Error lines also start with a URL ("<url> — <error>"), so they stay in the
    summary text rather than being listed as asylum cases.
    """
    summary, links = "", []
    for line in text.strip().splitlines():
        s = line.strip()
        if s.startswith("http") and " — " not in s:
            links.append(s)
        else:
            summary += line + "\n"
    return summary, links


LABEL = re.compile(r"^([A-Z][A-Za-z -]{0,30}:)(\s)")


def summary_html(summary: str) -> str:
    """Summary text as phone-friendly HTML: normal font, wrapped paragraphs.

    Blank lines separate paragraphs; a short leading "Label:" is bolded.
    (It used to go in a <pre> block, which wraps badly on a phone.)
    """
    paras = []
    for block in re.split(r"\n\s*\n", summary.strip()):
        lines = [LABEL.sub(r"<b>\1</b>\2", html.escape(l.strip(), quote=False))
                 for l in block.splitlines() if l.strip()]
        if lines:
            paras.append("<p style='margin:0 0 12px'>" + "<br>".join(lines) + "</p>")
    return "".join(paras)


def main() -> None:
    try:
        from pipeline.email_send import send_email
    except ModuleNotFoundError:
        from email_send import send_email

    subject_label = sys.argv[1]
    run_url = os.environ["RUN_URL"]
    job_type = os.environ.get("JOB_TYPE", "Classify")
    summary_file = os.environ.get("SUMMARY_FILE",
                                  os.environ.get("CLASSIFY_SUMMARY_FILE", "classify_summary.txt"))
    try:
        summary, asylum_links = parse_summary(open(summary_file).read())
    except FileNotFoundError:
        summary, asylum_links = "No summary available.", []

    status = resolve_status(os.environ["JOB_STATUS"], summary)
    icon = ICONS.get(status, "❌")

    links_html = (
        "<ul>" + "".join(f"<li><a href='{l}'>{l}</a></li>" for l in asylum_links) + "</ul>"
        if asylum_links
        else "<p>None found.</p>"
    )

    send_email(
        subject=f"{icon} {job_type} {subject_label} — {status}",
        html=(
            "<div style='font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;"
            "font-size:15px;line-height:1.45'>"
            f"<h3>{icon} {status}</h3>"
            f"{summary_html(summary)}"
            f"<h4>{os.environ.get('LINKS_HEADING', 'Asylum cases')} ({len(asylum_links)}):</h4>"
            f"{links_html}"
            f"<p><a href='{run_url}'>View logs</a></p></div>"
        ),
        text=f"{job_type} {subject_label} — {status}\n\n{summary}\n\n{run_url}",
    )


if __name__ == "__main__":
    main()
