"""Generic classifier for OpenAI-compatible free-tier providers.

Handles OpenRouter, Groq, GitHub Models, and HuggingFace Inference API.
All config is passed via env vars so the same script runs for all four
providers — only the workflow changes the values.

Reads env vars:
  PROVIDER_API_KEY    — API key for the provider
  PROVIDER_BASE_URL   — OpenAI-compatible base URL
  MODEL               — model name to use in API call
  MODEL_LABEL         — value stored in classifying_model column
  DATE_FROM           — classify opinions filed on/after this date (YYYY-MM-DD)
  DATE_TO             — classify opinions filed on/before this date (YYYY-MM-DD)
  CLASSIFY_LIMIT      — max opinions to classify (default: 500)
  CLASSIFY_SUMMARY_FILE — path to write summary for email notification
  KEYWORD_PREFILTER   — "v2" to mark opinions with no asylum/immigration keyword
                        anywhere in the full text as not asylum-related without an
                        LLM call (classifying_model "keyword-prefilter-v2"); unset = off.
                        Evaluated in experiments/results/keyword_prefilter/summary.md.

Provider config reference:
  OpenRouter:     base_url=https://openrouter.ai/api/v1
  Groq:           base_url=https://api.groq.com/openai/v1
  GitHub Models:  base_url=https://models.inference.ai.azure.com
  HuggingFace:    base_url=https://api-inference.huggingface.co/v1/
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import fitz  # pymupdf
import requests
from openai import OpenAI

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.supabase_client import get_client
from pipeline.classify_shared import CLASSIFICATION_PROMPT, insert_into_asylum_cases
from pipeline.keyword_prefilter import PREFILTERS, has_asylum_keywords
from pipeline.run_status import (USAGE, backlog_mode, deadline_passed, exit_code,
                                 is_rate_limited, record_usage, resolve_date,
                                 should_stop_early)


MAX_TEXT_CHARS = 6000
# Below this much text the PDF is probably scanned or empty: never skip it on keywords.
PREFILTER_MIN_CHARS = 500


def full_text_from_pdf(pdf_url: str) -> str:
    """Download a PDF and extract all of its text."""
    response = requests.get(pdf_url, timeout=30)
    response.raise_for_status()
    doc = fitz.open(stream=response.content, filetype="pdf")
    return "\n".join(page.get_text() for page in doc)


def extract_text_from_pdf(pdf_url: str) -> str:
    """Download a PDF and extract the text the model sees (first MAX_TEXT_CHARS)."""
    return full_text_from_pdf(pdf_url)[:MAX_TEXT_CHARS]


def prefilter_skips(text: str, version: str) -> bool:
    """True if the keyword pre-filter says this opinion can't be asylum-related."""
    return len(text) >= PREFILTER_MIN_CHARS and not has_asylum_keywords(text, PREFILTERS[version])


def classify_opinion(client: OpenAI, model: str, pdf_url: str, text: str | None = None) -> bool:
    """Extract PDF text and classify via the provider. Returns True if asylum-related.

    Pass `text` (already downloaded) to avoid fetching the PDF again.
    """
    text = (text if text is not None else extract_text_from_pdf(pdf_url))[:MAX_TEXT_CHARS]

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": f"{CLASSIFICATION_PROMPT}\n\nOpinion text:\n{text}",
            }
        ],
        temperature=0,
    )
    record_usage(response)

    raw = response.choices[0].message.content.strip()
    # Strip reasoning model <think>…</think> blocks (e.g. DeepSeek-R1)
    import re
    raw = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL).strip()
    # Strip markdown fences if present
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    result = json.loads(raw)
    answer = result.get("answer", "").strip().lower()
    return answer == "yes"


def classify_opinion_cloudflare(api_key: str, base_url: str, model: str, pdf_url: str,
                                text: str | None = None) -> bool:
    """Classify via Cloudflare Workers AI native endpoint. Returns True if asylum-related."""
    text = (text if text is not None else extract_text_from_pdf(pdf_url))[:MAX_TEXT_CHARS]

    resp = requests.post(
        f"{base_url.rstrip('/')}/{model}",
        headers={"Authorization": f"Bearer {api_key}"},
        json={"messages": [
            {"role": "user", "content": f"{CLASSIFICATION_PROMPT}\n\nOpinion text:\n{text}"}
        ], "max_tokens": 2048},
        timeout=120,
    )
    resp.raise_for_status()
    data = resp.json()
    raw = data["result"]["response"]
    import re
    raw = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL).strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    result = json.loads(raw)
    answer = result.get("answer", "").strip().lower()
    return answer == "yes"


def fetch_unclassified(supabase, limit: int, date_from: str | None, date_to: str | None, order: str = "desc") -> list[dict]:
    """Fetch unclassified opinions, optionally filtered by date range."""
    query = (
        supabase.table("all_opinions")
        .select("link, case_title, case_number, date_filed, published_status")
        .is_("asylum_related", "null")
    )
    if date_from:
        query = query.gte("date_filed", date_from)
    if date_to:
        query = query.lte("date_filed", date_to)
    query = query.order("date_filed", desc=(order == "desc")).limit(limit)
    return query.execute().data


def run(stats: dict | None = None) -> int:
    """Classify pending opinions in the assigned date range. Returns count classified.

    If `stats` is given, it is filled with {"classified", "errors", "pending",
    "prefiltered", "stop_reason", "requests", "prompt_tokens", "completion_tokens"}.
    "classified" includes opinions the keyword pre-filter settled ("prefiltered").

    DATE_FROM / DATE_TO accept relative dates such as "-7d". In BACKLOG_MODE a
    rate-limit response ends the run cleanly (stop_reason "rate_limit") instead
    of counting as an error, and RUN_DEADLINE_EPOCH stops it before the job's
    time limit (stop_reason "time_budget").
    """
    api_key = os.environ.get("PROVIDER_API_KEY")
    base_url = os.environ.get("PROVIDER_BASE_URL")
    model = os.environ.get("MODEL")
    model_label = os.environ.get("MODEL_LABEL")
    date_from = resolve_date(os.environ.get("DATE_FROM"))
    date_to = resolve_date(os.environ.get("DATE_TO"))
    limit = int(os.environ.get("CLASSIFY_LIMIT", "500"))
    order = os.environ.get("CLASSIFY_ORDER", "desc")
    prefilter = os.environ.get("KEYWORD_PREFILTER") or None
    if prefilter and prefilter not in PREFILTERS:
        raise RuntimeError(f"KEYWORD_PREFILTER={prefilter!r}; expected one of {sorted(PREFILTERS)}.")

    for var, name in [(api_key, "PROVIDER_API_KEY"), (base_url, "PROVIDER_BASE_URL"),
                      (model, "MODEL"), (model_label, "MODEL_LABEL")]:
        if not var:
            raise RuntimeError(f"{name} is not set.")

    is_cloudflare = "/ai/run" in base_url
    client = None if is_cloudflare else OpenAI(base_url=base_url, api_key=api_key)
    supabase = get_client()

    range_label = f"{date_from or 'any'} to {date_to or 'any'}"
    pending = fetch_unclassified(supabase, limit, date_from, date_to, order)
    print(f"Found {len(pending)} unclassified opinions ({range_label})")

    classified = 0
    errors = 0
    error_lines: list[str] = []
    asylum_links = []
    prefiltered = 0
    stop_reason = ""
    stop_detail = ""
    usage_start = dict(USAGE)

    for i, opinion in enumerate(pending):
        if deadline_passed():
            stop_reason = "time_budget"
            print("Time budget used up — stopping.")
            break
        link = opinion["link"]
        print(f"[{i + 1}/{len(pending)}] {opinion.get('case_title', link)}")

        try:
            text = full_text_from_pdf(link) if prefilter else None
            if text is not None and prefilter_skips(text, prefilter):
                is_asylum, decided_by = False, f"keyword-prefilter-{prefilter}"
                prefiltered += 1
            elif is_cloudflare:
                is_asylum = classify_opinion_cloudflare(api_key, base_url, model, link, text=text)
                decided_by = model_label
            else:
                is_asylum = classify_opinion(client, model, link, text=text)
                decided_by = model_label
            now = datetime.now(timezone.utc).isoformat()

            supabase.table("all_opinions").update({
                "asylum_related": is_asylum,
                "classified_at": now,
                "classifying_model": decided_by,
            }).eq("link", link).execute()

            if is_asylum:
                insert_into_asylum_cases(supabase, opinion)
                asylum_links.append(link)
                print(f"  -> asylum-related")
            else:
                print("  -> not asylum-related" +
                      (" (no keywords; no model call)" if decided_by != model_label else ""))

            classified += 1

        except json.JSONDecodeError as e:
            print(f"  ERROR: invalid JSON from model: {e}")
            errors += 1
            error_lines.append(f"{link} — Invalid JSON: {e}")
        except Exception as e:
            print(f"  ERROR: {e}")
            if backlog_mode() and is_rate_limited(str(e)):
                stop_reason = "rate_limit"
                stop_detail = str(e)[:200]
                print("  Rate limit reached — backlog run stops here.")
                break
            errors += 1
            error_lines.append(f"{link} — {e}")
            if should_stop_early(str(e)):
                stop_reason = "provider_error"
                stop_detail = str(e)[:200]
                print("  Provider error that will affect every opinion (rate limit, quota, "
                      "auth, or model unavailable) — stopping early.")
                break

    if not stop_reason:
        stop_reason = "limit_reached" if len(pending) >= limit else "backlog_empty"
    used = {k: USAGE[k] - usage_start[k] for k in USAGE}
    print(f"Done. Classified {classified}/{len(pending)} opinions. Stop: {stop_reason}")

    summary_file = os.environ.get("CLASSIFY_SUMMARY_FILE")
    if summary_file:
        with open(summary_file, "w") as f:
            f.write(f"Model: {model_label}\n")
            f.write(f"Range: {date_from} to {date_to}\n")
            f.write(f"Classified {classified}/{len(pending)} opinions\n")
            f.write(f"Errors: {errors}\n")
            f.write(f"Stop: {stop_reason}" + (f" — {stop_detail}" if stop_detail else "") + "\n")
            f.write(f"Requests: {used['requests']}  Prompt tokens: {used['prompt_tokens']}  "
                    f"Completion tokens: {used['completion_tokens']}\n")
            if prefilter:
                f.write(f"Skipped by keyword pre-filter ({prefilter}, no model call): "
                        f"{prefiltered}\n")
            f.write(f"Asylum-related: {len(asylum_links)}\n")
            for link in asylum_links:
                f.write(f"  {link}\n")
            if error_lines:
                f.write(f"\nERRORS ({len(error_lines)}):\n")
                for line in error_lines:
                    f.write(f"  {line}\n")

    if stats is not None:
        stats.update(classified=classified, errors=errors, pending=len(pending),
                     prefiltered=prefiltered, stop_reason=stop_reason, **used)
    return classified


if __name__ == "__main__":
    _stats: dict = {}
    run(stats=_stats)
    _code = exit_code(_stats["classified"], _stats["errors"])
    if _code:
        print(f"FAILED: 0 opinions classified, {_stats['errors']} errors.")
    sys.exit(_code)
