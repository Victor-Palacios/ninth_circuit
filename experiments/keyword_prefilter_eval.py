"""Evaluate the keyword pre-filter against every opinion already classified as asylum-related.

For the pre-filter to be safe it must match 100% of opinions the LLM classified as
asylum-related (recall). Its usefulness is the share of non-asylum opinions it would
let us skip without an LLM call (skip rate), estimated on a random sample of opinions
the model (not the pre-filter) labeled non-asylum.

Opinions the pre-filter itself skipped are never read by a model, so a mistake there
would not show up in the recall check. The audit covers that: a random sample of them
is sent to the production model (if PROVIDER_* env vars are set), and any it calls
asylum-related is reported as a miss. Two safeguards keep the audit meaningful:
  * Fallback: while there are fewer real pre-filter skips than --audit-sample (e.g.
    right after the filter went live), the sample is topped up with "would-be skips":
    sampled opinions an earlier model labeled non-asylum that have no keyword, i.e.
    exactly what the filter would skip.
  * Controls: --audit-controls known asylum opinions are added. The model must call
    them asylum-related; if it doesn't, or the audit can't run, the audit itself is
    reported as broken (⚠️ email) instead of passing silently.

Reads SUPABASE_URL / SUPABASE_SECRET_KEY, and for the audit PROVIDER_API_KEY /
PROVIDER_BASE_URL / MODEL. Writes to experiments/results/keyword_prefilter/:
  summary.md       recall and skip rate per variant, audit, failures, keyword frequencies
  misses.csv       asylum-classified opinions a variant would have wrongly skipped
  positives.csv    per-opinion keyword hits for every asylum-classified opinion
  negatives.csv    per-opinion keyword hits for the sampled non-asylum opinions
  audit.csv        each audited opinion, its source (skip / fallback / control) and the model's answer
and, with --email-summary, a short summary for pipeline/notify.py.

Exit code 1 if the production pre-filter missed any asylum case (recall check or
audit), so a scheduled run shows as failed and the email is marked ❌.

Usage: python experiments/keyword_prefilter_eval.py [--neg-sample 2000] [--audit-sample 100]
         [--audit-controls 3] [--workers 16] [--email-summary FILE]
"""

import argparse
import csv
import os
import random
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import fitz  # pymupdf
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.supabase_client import get_client
from pipeline.classify_free import MAX_TEXT_CHARS, classify_opinion
from pipeline.keyword_prefilter import V1_PATTERN, V2_PATTERN, matched_keywords, normalize

OUT_DIR = Path(__file__).resolve().parent / "results" / "keyword_prefilter"
MIN_TEXT_CHARS = 500  # below this the PDF is likely scanned/empty; never skip those
PRODUCTION = "v2_full_normalized"  # the variant the classifier uses (KEYWORD_PREFILTER=v2)
PREFILTER_LABEL = "keyword-prefilter-v2"  # classifying_model of opinions it skipped

# (name, description, function(text) -> set of matched keywords)
VARIANTS = [
    ("v1_first6000_raw", "v1 keywords, first 6,000 chars (what the model sees), raw text",
     lambda t: matched_keywords(t[:MAX_TEXT_CHARS], V1_PATTERN)),
    ("v1_full_raw", "v1 keywords, full text, raw",
     lambda t: matched_keywords(t, V1_PATTERN)),
    ("v1_full_normalized", "v1 keywords, full text, hyphenated line breaks joined",
     lambda t: matched_keywords(normalize(t), V1_PATTERN)),
    ("v2_full_normalized", "v1 plus immigration-proceeding signals, full text, normalized",
     lambda t: matched_keywords(normalize(t), V2_PATTERN)),
]


def fetch_all(supabase, asylum_related: bool, classifying_model: str | None = None) -> list[dict]:
    rows, offset, page = [], 0, 1000
    while True:
        query = (supabase.table("all_opinions")
                 .select("link, case_title, date_filed, published_status, classifying_model")
                 .eq("asylum_related", asylum_related))
        if classifying_model:
            query = query.eq("classifying_model", classifying_model)
        batch = query.order("id").range(offset, offset + page - 1).execute().data
        rows += batch
        if len(batch) < page:
            return rows
        offset += page


def pdf_text(link: str) -> tuple[str | None, str | None]:
    for attempt in range(3):
        try:
            r = requests.get(link, timeout=60)
            r.raise_for_status()
            doc = fitz.open(stream=r.content, filetype="pdf")
            return "\n".join(page.get_text() for page in doc), None
        except Exception as e:  # noqa: BLE001 — record and move on
            err = f"{type(e).__name__}: {e}"[:200]
            time.sleep(2 * (attempt + 1))
    return None, err


def evaluate(row: dict) -> dict:
    text, err = pdf_text(row["link"])
    out = {**row, "error": err, "chars": len(text) if text else 0}
    if text:
        for name, _, fn in VARIANTS:
            out[name] = sorted(fn(text))
        out["snippet"] = " ".join(text[:400].split())
    return out


def audit(rows: list[dict], workers: int) -> list[dict]:
    """Ask the production model about opinions the pre-filter skipped."""
    from openai import OpenAI
    client = OpenAI(base_url=os.environ["PROVIDER_BASE_URL"], api_key=os.environ["PROVIDER_API_KEY"])
    model = os.environ["MODEL"]

    def check(row):
        text, err = pdf_text(row["link"])
        if err:
            return {**row, "model_says_asylum": "", "error": err}
        try:
            return {**row, "model_says_asylum": classify_opinion(client, model, row["link"], text=text),
                    "error": ""}
        except Exception as e:  # noqa: BLE001 — record and move on
            return {**row, "model_says_asylum": "", "error": f"{type(e).__name__}: {e}"[:200]}

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(check, rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--neg-sample", type=int, default=2000)
    ap.add_argument("--audit-sample", type=int, default=100)
    ap.add_argument("--audit-controls", type=int, default=3)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--email-summary", default=None)
    args = ap.parse_args()

    supabase = get_client()
    positives = fetch_all(supabase, True)
    # The skip rate is measured on opinions a model labeled non-asylum; the pre-filter's
    # own skips have no keywords by definition and would inflate it.
    negatives_all = [r for r in fetch_all(supabase, False)
                     if not (r.get("classifying_model") or "").startswith("keyword-prefilter")]
    prefilter_skips = fetch_all(supabase, False, PREFILTER_LABEL)
    random.seed(0)
    negatives = random.sample(negatives_all, min(args.neg_sample, len(negatives_all)))
    to_audit = [{**r, "source": "pre-filter skip"} for r in
                random.sample(prefilter_skips, min(args.audit_sample, len(prefilter_skips)))]
    print(f"asylum-classified: {len(positives)}  non-asylum (model-labeled): {len(negatives_all)} "
          f"(sampling {len(negatives)})  pre-filter skips: {len(prefilter_skips)}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        pos = list(pool.map(evaluate, positives))
        print("positives done", flush=True)
        neg = list(pool.map(evaluate, negatives))

    ok_pos = [r for r in pos if r["chars"] >= MIN_TEXT_CHARS]
    ok_neg = [r for r in neg if r["chars"] >= MIN_TEXT_CHARS]
    # Fallback: top up with would-be skips; controls: known asylum opinions.
    would_skip = [r for r in ok_neg if not r[PRODUCTION]]
    fallback = [{**r, "source": "fallback: would-be skip"} for r in
                random.sample(would_skip, min(max(args.audit_sample - len(to_audit), 0), len(would_skip)))]
    strong = [r for r in ok_pos if {"asylum", "persecut"} <= set(r[PRODUCTION])]
    controls = [{**r, "source": "control: known asylum"} for r in
                random.sample(strong, min(args.audit_controls, len(strong)))]
    can_audit = all(os.environ.get(v) for v in ("PROVIDER_API_KEY", "PROVIDER_BASE_URL", "MODEL"))
    print(f"audit: {len(to_audit)} pre-filter skips, {len(fallback)} fallback, "
          f"{len(controls)} controls", flush=True)
    audited = audit(to_audit + fallback + controls, workers=4) if can_audit else []

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    names = [n for n, _, _ in VARIANTS]
    fields = ["link", "case_title", "date_filed", "published_status", "classifying_model",
              "chars", "error"] + names
    for fname, rows in (("positives.csv", pos), ("negatives.csv", neg)):
        with open(OUT_DIR / fname, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                w.writerow({**r, **{n: ";".join(r.get(n, [])) for n in names}})

    lines = [
        "# Keyword pre-filter evaluation", "",
        f"- Asylum-classified opinions: **{len(pos)}** "
        f"(text extracted for {len(ok_pos)}; download failed for "
        f"{sum(1 for r in pos if r['error'])}; under {MIN_TEXT_CHARS} chars of text for "
        f"{sum(1 for r in pos if not r['error'] and r['chars'] < MIN_TEXT_CHARS)})",
        f"- Non-asylum opinions: {len(negatives_all)} in total; random sample of "
        f"**{len(neg)}** (text extracted for {len(ok_neg)})",
        f"- Opinions with under {MIN_TEXT_CHARS} chars of text are never skipped by the filter, "
        "so they are excluded from both rates.", "",
        "| Variant | Description | Recall on asylum-classified (must be 100%) | Missed | "
        "Skip rate on non-asylum sample |",
        "|---|---|---|---|---|",
    ]
    misses = []
    for name, desc, _ in VARIANTS:
        missed = [r for r in ok_pos if not r[name]]
        skipped = [r for r in ok_neg if not r[name]]
        lines.append(f"| `{name}` | {desc} | {1 - len(missed) / max(len(ok_pos), 1):.4%} | "
                     f"{len(missed)} | {len(skipped) / max(len(ok_neg), 1):.1%} |")
        misses += [{**r, "variant": name} for r in missed]

    with open(OUT_DIR / "misses.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["variant"] + fields[:6] + ["snippet"], extrasaction="ignore")
        w.writeheader()
        w.writerows(misses)

    checked = [r for r in audited if not r["error"]]
    audit_found = [r for r in checked if not r["source"].startswith("control")
                   and r["model_says_asylum"] is True]
    audit_errors = [r for r in audited if r["error"]]
    ctl = [r for r in checked if r["source"].startswith("control")]
    ctl_missed = [r for r in ctl if r["model_says_asylum"] is not True]
    # The audit proves nothing unless it ran and the model recognized the known asylum cases.
    audit_broken = (not can_audit or not ctl or bool(ctl_missed)
                    or len(audit_errors) > len(audited) / 2)
    with open(OUT_DIR / "audit.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "link", "case_title", "date_filed",
                                          "published_status", "model_says_asylum", "error"],
                           extrasaction="ignore")
        w.writeheader()
        w.writerows(audited)
    if not can_audit:
        audit_line = "Audit not run: PROVIDER_API_KEY / PROVIDER_BASE_URL / MODEL not set."
    else:
        n_skip = sum(r["source"] == "pre-filter skip" for r in checked)
        n_fb = sum(r["source"].startswith("fallback") for r in checked)
        audit_line = (f"Model `{os.environ['MODEL']}` re-checked {n_skip} real pre-filter skips "
                      f"(of {len(prefilter_skips)}) and {n_fb} fallback would-be skips: it called "
                      f"**{len(audit_found)}** asylum-related. Self-check: it recognized "
                      f"{len(ctl) - len(ctl_missed)} of {len(ctl)} known asylum controls. "
                      f"{len(audit_errors)} opinions could not be checked.")
        if n_fb:
            audit_line += (" (Fallback used because there are fewer real pre-filter skips than "
                           "the audit sample size.)")
    if audit_broken:
        audit_line += (" AUDIT SELF-CHECK FAILED: the audit did not run properly, so it cannot "
                       "vouch for the pre-filter this time.")
    lines += ["", "## Audit of opinions the pre-filter skips", "", audit_line]
    lines += [f"- {r['link']} ({r['case_title']}; {r['source']})" for r in audit_found]

    last = names[-1]
    pos_kw = Counter(k for r in ok_pos for k in r[last])
    neg_kw = Counter(k for r in ok_neg for k in r[last])
    single = Counter(r[last][0] for r in ok_pos if len(r[last]) == 1)
    lines += ["", f"## Keyword frequency (`{last}`)", "",
              "| Keyword | % of asylum-classified containing it | % of non-asylum sample containing it |",
              "|---|---|---|"]
    for k in sorted(set(pos_kw) | set(neg_kw), key=lambda k: -pos_kw[k]):
        lines.append(f"| `{k}` | {pos_kw[k] / max(len(ok_pos), 1):.1%} | "
                     f"{neg_kw[k] / max(len(ok_neg), 1):.1%} |")
    lines += ["", "Asylum-classified opinions that matched exactly one keyword "
              f"(most fragile): {sum(single.values())} — " +
              ", ".join(f"`{k}` {v}" for k, v in single.most_common())]
    (OUT_DIR / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

    prod_missed = [r for r in ok_pos if not r[PRODUCTION]]
    if args.email_summary:
        n_neg_skip = sum(1 for r in ok_neg if not r[PRODUCTION])
        verdict = []
        if prod_missed:
            verdict += [f"ACTION NEEDED ({len(prod_missed)} recall misses): labeled asylum-related but "
                        "contain no pre-filter keyword. If the label is wrong, fix it with the "
                        "'Fix — mark opinions not asylum-related' workflow; if it is right, the "
                        "keyword list (pipeline/keyword_prefilter.py) needs a new term.", ""]
        if audit_found:
            verdict += [f"ACTION NEEDED ({len(audit_found)} audit finds): these are labeled not "
                        "asylum-related and contain no pre-filter keyword, but the model says they "
                        "are asylum-related. If the model is right, the label must be changed to "
                        "asylum-related and the keyword list needs a new term; if the model is "
                        "wrong, nothing to do.", ""]
        if audit_broken:
            verdict += ["CHECK THE AUDIT: it did not run properly (see Audit below and audit.csv), "
                        "so this run does not confirm the pre-filter is safe. Re-run the workflow "
                        "by hand once the cause is fixed.", ""]
        if not verdict:
            verdict = ["No action needed: the pre-filter is still safe to use.", ""]
        if can_audit:
            audit_lines = [f"Audit: the model re-checked {n_skip} opinions the pre-filter skipped "
                     f"(of {len(prefilter_skips)})"
                     + (f" plus {n_fb} would-be skips" if n_fb else "") + ".",
                     f"Found asylum-related: {len(audit_found)}",
                     f"Self-check: {len(ctl) - len(ctl_missed)} of {len(ctl)} known asylum "
                     "cases recognized",
                     f"Could not check: {len(audit_errors)}",
                     f"Model: {os.environ['MODEL']}"]
        else:
            audit_lines = [audit_line.replace("**", "").replace("`", "")]
        email = [
            f"Processed: {len(ok_pos) + len(ok_neg) + len(audited)}  "
            f"Errors: {len(audit_errors) + len(ctl_missed) + int(audit_broken)}",
            "",
            *verdict,
            f"Recall: {len(ok_pos) - len(prod_missed)} of {len(ok_pos)} asylum-related "
            f"opinions match the pre-filter ({PRODUCTION})",
            f"Skip rate: {n_neg_skip / max(len(ok_neg), 1):.1%} of {len(ok_neg)} sampled "
            "non-asylum opinions would be skipped",
            "",
            *audit_lines,
            "",
        ]
        email += ["Full results: experiments/results/keyword_prefilter/summary.md", ""]
        email += [r["link"] for r in prod_missed + audit_found]
        Path(args.email_summary).write_text("\n".join(email) + "\n")
    if prod_missed or audit_found:
        print(f"FAILED: pre-filter missed {len(prod_missed)} asylum-classified opinions; "
              f"audit found {len(audit_found)}.")
        sys.exit(1)


if __name__ == "__main__":
    main()
