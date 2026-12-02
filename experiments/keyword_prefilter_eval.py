"""Evaluate the keyword pre-filter against every opinion already classified as asylum-related.

For the pre-filter to be safe it must match 100% of opinions the LLM classified as
asylum-related (recall). Its usefulness is the share of non-asylum opinions it would
let us skip without an LLM call (skip rate), estimated on a random sample.

Reads SUPABASE_URL / SUPABASE_SECRET_KEY. Writes to experiments/results/keyword_prefilter/:
  summary.md       recall and skip rate per variant, failures, keyword frequencies
  misses.csv       asylum-classified opinions a variant would have wrongly skipped
  positives.csv    per-opinion keyword hits for every asylum-classified opinion
  negatives.csv    per-opinion keyword hits for the sampled non-asylum opinions

Usage: python experiments/keyword_prefilter_eval.py [--neg-sample 2000] [--workers 16]
"""

import argparse
import csv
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
from pipeline.classify_free import MAX_TEXT_CHARS
from pipeline.keyword_prefilter import V1_PATTERN, V2_PATTERN, matched_keywords, normalize

OUT_DIR = Path(__file__).resolve().parent / "results" / "keyword_prefilter"
MIN_TEXT_CHARS = 500  # below this the PDF is likely scanned/empty; never skip those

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


def fetch_all(supabase, asylum_related: bool) -> list[dict]:
    rows, offset, page = [], 0, 1000
    while True:
        batch = (supabase.table("all_opinions")
                 .select("link, case_title, date_filed, published_status, classifying_model")
                 .eq("asylum_related", asylum_related)
                 .order("id")
                 .range(offset, offset + page - 1)
                 .execute().data)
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--neg-sample", type=int, default=2000)
    ap.add_argument("--workers", type=int, default=16)
    args = ap.parse_args()

    supabase = get_client()
    positives = fetch_all(supabase, True)
    negatives_all = fetch_all(supabase, False)
    random.seed(0)
    negatives = random.sample(negatives_all, min(args.neg_sample, len(negatives_all)))
    print(f"asylum-classified: {len(positives)}  non-asylum: {len(negatives_all)} "
          f"(sampling {len(negatives)})", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        pos = list(pool.map(evaluate, positives))
        print("positives done", flush=True)
        neg = list(pool.map(evaluate, negatives))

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

    ok_pos = [r for r in pos if r["chars"] >= MIN_TEXT_CHARS]
    ok_neg = [r for r in neg if r["chars"] >= MIN_TEXT_CHARS]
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


if __name__ == "__main__":
    main()
