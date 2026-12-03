# Ninth Circuit Asylum Pipeline

Automated pipeline for collecting, classifying, and analyzing U.S. Court of Appeals for the Ninth Circuit asylum decisions.

## Executive Summary

The Ninth Circuit Asylum Pipeline is a fully automated system that identifies and analyzes asylum-related court decisions from the U.S. Court of Appeals for the Ninth Circuit — the largest federal appellate court in the United States.

**Problem:** Thousands of Ninth Circuit opinions are published each year, but only a fraction involve asylum, withholding of removal, or Convention Against Torture (CAT) relief. Manually reading and coding these decisions for legal research is prohibitively time-consuming.

**Solution:** A three-stage AI pipeline that runs daily with zero ongoing API cost:

1. **Fetch** — Scrapes every new opinion from ca9.uscourts.gov (published and unpublished)
2. **Classify** — A free-tier LLM reads each opinion and flags whether it is asylum-related (~26% are)
3. **Extract** — For asylum cases only, a second LLM call extracts 70+ structured legal features with supporting evidence quotes from the full opinion text

**Key metrics (as of April 2026):**

| Metric | Value |
|--------|-------|
| Opinions collected | 5,779+ |
| Asylum cases extracted | 5,779 |
| Legal features per case | 70+ (each with evidence quote) |
| Ongoing API cost | $0 (free-tier LLMs) |
| Automation | Fully automated via GitHub Actions |

**Features extracted** include: country of origin, relief types requested, protected grounds, nexus analysis, past persecution details, persecutor identity, credibility findings, statutory bars, and final disposition — each paired with the exact quote from the opinion.

**Technology stack:**
- **AI:** NVIDIA Llama 3.3 70B Instruct (free-tier API)
- **Database:** Supabase (PostgreSQL)
- **Frontend:** Next.js on Vercel — searchable, filterable case browser
- **Orchestration:** GitHub Actions (daily cron jobs)
- **Backup:** Hugging Face Datasets (daily JSON export with full git history)
- **Tracking:** MLflow experiment tracking (Supabase Postgres backend)

**Cost efficiency:** The two-step classify-then-extract design filters out ~74% of opinions before the expensive extraction step, achieving ~4x cost savings. By using exclusively free-tier LLM APIs, the pipeline runs at $0 ongoing cost after an initial $36 spend on Gemini 2.5 Pro for the first 769 extractions.

## Architecture

```
ca9.uscourts.gov (RSS + HTML)
        |
        v
  [1. Fetch] ──> all_opinions table (every opinion)
        |
        v
  [2. Classify] ──> Free LLMs (OpenRouter/NVIDIA/Cloudflare/Groq/HuggingFace) mark asylum_related = true/false
        |
        v
  [3. Extract] ──> asylum_cases table (70+ legal features per case)
        |
        v
  Supabase ──> asylum-viewer (Next.js)
```

**Data sources:**
- Published opinions: `ca9.uscourts.gov/opinions/` (RSS + scrape)
- Unpublished memoranda: `ca9.uscourts.gov/memoranda/` (RSS + scrape)

**Classification:** Free-tier LLMs via GitHub Actions (OpenRouter, NVIDIA, Cloudflare, Groq, HuggingFace) — no cost per call.

**Extraction:** Free-tier LLMs (Groq, HuggingFace) for structured feature extraction from asylum cases. Gemini 2.5 Pro was used historically but is no longer active.

**Why two separate AI steps?** Classification is a cheap yes/no call (~3,250 tokens). Extraction is expensive — it returns evidence quotes for 60+ fields (~6,900 tokens, mostly output). Since ~74% of opinions are not asylum-related, running extraction on everything would be ~4x more expensive. The two-step filter keeps costs low.

**Historical Gemini costs** (Gemini 2.5 Pro: $1.25/1M input tokens, $10/1M output tokens):

| Operation | Tokens (avg) | Cost per 100 calls |
|-----------|-------------|-------------------|
| Extract | ~6,900 (output-heavy) | ~$3.50 |

All classification and extraction now uses free-tier LLMs. Gemini 2.5 Pro was used for the initial extraction run — observed spend: about $36 for 769 extractions ($27 extract, $9 GCP infrastructure).

## Database

Three tables in Supabase:

| Table | Purpose |
|-------|---------|
| `all_opinions` | Every Ninth Circuit opinion with metadata and asylum classification |
| `asylum_cases` | Asylum cases only, with 70+ extracted legal features |
| `extraction_runs` | MLflow backend tables (experiments, runs, params, metrics, artifacts) |

## Project Structure

```
pipeline/          Core pipeline (fetch, classify_free, extract, backfill, rag_ingest)
rag_api/           FastAPI backend for the RAG chatbot (deployed on Render)
data/              FAISS index + chunk metadata (Git LFS)
evaluation/        RAG eval harness (questions + groundedness/citation/latency)
lib/               Shared utilities (Supabase client, Gemini client, config)
cloud/             GCP deployment (Dockerfile, deploy.sh, Cloud Run entry points)
experiments/       MLflow experiment tracking (local server startup script, artifacts)
asylum-viewer/     Next.js frontend (deployed on Vercel) — table + chat panel
logs/              Per-provider CSV logs of classifier runs
reports/           Stats outputs and curated sample CSVs
```

## Setup

### 1. Create a virtual environment

```bash
python3 -m venv ninthc
source ninthc/bin/activate
pip install -r requirements.txt
```

### 2. Set environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

Required variables:
- `SUPABASE_URL` — Your Supabase project URL
- `SUPABASE_SECRET_KEY` — Supabase service-role key (admin access)
- `GCP_PROJECT_ID` — Google Cloud project ID
- `GCP_REGION` — GCP region (default: us-central1)
- `NVIDIA_API_KEY` — NVIDIA NIM free-tier key (for classify, extract, and RAG)

### 3. Run database migrations

Execute the SQL files in `db/migrations/` in order via the Supabase SQL editor.

### 4. (RAG only) Install Git LFS

The FAISS index and chunk-metadata Parquet are tracked via Git LFS:

```bash
brew install git-lfs    # or apt-get install git-lfs
git lfs install
git lfs pull            # pull data/index.faiss + data/metadata.parquet
```

## Usage

### Run the full pipeline locally

```bash
set -a && source .env && set +a
source ninthc/bin/activate
python3 cloud/main.py
```

### Run individual steps

```bash
set -a && source .env && set +a && source ninthc/bin/activate

# Fetch new opinions from ca9.uscourts.gov
python3 -m pipeline.fetch

# Classify pending opinions (free-tier LLMs)
python3 -m pipeline.classify_free --limit 10

# Extract features from asylum cases
python3 -m pipeline.extract --limit 5

# Backfill historical data
python3 -m pipeline.backfill --start-date 2020-01-01 --end-date 2025-12-31
```

## Scheduling

All scheduled jobs run on GitHub Actions (free). The pipeline sends an email via Gmail SMTP after each classify, extract, and backlog job (`GMAIL_USER` + `GMAIL_APP_PASSWORD`).

The three NVIDIA jobs share one concurrency group (`nvidia-pipeline`), so they run one after another and never overlap. NVIDIA does not publish its free-tier daily limit; the backlog log records how far each run got before a rate-limit response, so the real limit can be read from it over time.

| Job | Schedule (UTC) | What it does |
|-----|----------------|--------------|
| `fetch` | Daily 15:00 | Scrape new opinions from ca9.uscourts.gov |
| `classify_nvidia` | Daily 17:00 | Classify opinions filed in the last 7 days via NVIDIA (all of them; stops starting new ones after 5 hours) |
| `extract_nvidia` | After `classify_nvidia` | Extract asylum cases filed in the last 7 days (all of them; stops starting new ones after 60 minutes) |
| `backlog_nvidia` | After `extract_nvidia` | Classify, then extract, everything older still pending until NVIDIA rate-limits the key; weekends capped at the best weekday run. Logged to `logs/backlog_nvidia.csv` |
| `backup` | Daily 19:00 | Export asylum_cases to Hugging Face Datasets (`vpal/asylum-cases`) |
| `classify_openrouter` | Manual only | Disabled |
| `classify_cloudflare` | Manual only | Disabled |
| `classify_groq` | Manual only | Disabled |
| `classify_huggingface` | Manual only | Disabled |
| `extract_groq` | Manual only | Disabled |
| `extract_cloudflare` | Manual only | Disabled |
| `extract_openrouter` | Manual only | Disabled |
| `extract_huggingface` | Manual only | Disabled |

**Backup storage:** `asylum_cases.json` is pushed to a Hugging Face Dataset repo on every run. Hugging Face's git history preserves every snapshot indefinitely for free — no lifecycle policy needed.

### Classification providers

Only NVIDIA is active; all others are disabled or historical.

| Provider | Model | `classifying_model` value | Context window | Classified/day |
|----------|-------|--------------------------|:--------------:|:--------------:|
| NVIDIA | Nemotron 3 Ultra 550B-A55B | `nemotron-3-ultra-550b-a55b` | 1M tokens | up to 200 (batch limit) |
| NVIDIA (retired 2026-08-26) | Llama 3.3 70B | `llama-3.3-70b-instruct` | 128K tokens | ~1,916 |
| OpenRouter | trinity-large-preview | `arcee-ai/trinity-large-preview:free` | 128K tokens | ~1,365 |
| Cloudflare | DeepSeek-R1 32B | `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` | 128K tokens | ~33 |
| HuggingFace | Llama 3.3 70B | `meta-llama/Llama-3.3-70B-Instruct` | 128K tokens | ~60 |
| Groq | Llama 3.3 70B | `llama-3.3-70b-versatile` | 128K tokens | ~71 |
| Vertex AI (historical) | Gemini 2.5 Pro | `gemini-2.5-pro` | 1M tokens | ~4,790 |

**Note:** The pipeline truncates PDF text to 6,000 chars per opinion (`MAX_TEXT_CHARS`), so no model approaches its context limit in practice.

**Total unclassified: 13 rows** (as of 2026-04-01).

### Extraction providers

Extraction converts each asylum case PDF into 70+ structured legal features. Providers use non-overlapping date ranges or directions so no case is processed twice.

| Provider | Model | `extraction_model` value | Context window | Year | Pending |
|----------|-------|--------------------------|:--------------:|:----:|:-------:|
| NVIDIA | Nemotron 3 Ultra 550B-A55B | `nemotron-3-ultra-550b-a55b` | 1M tokens | 2020+ | — |
| NVIDIA (retired 2026-08-26) | Llama 3.3 70B | `llama-3.3-70b-instruct` | 128K tokens | — | — |
| Groq | Llama 3.3 70B | `llama-3.3-70b-versatile` | 128K tokens | — | — |
| Cloudflare | DeepSeek-R1 32B | `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` | 128K tokens | — | — |
| OpenRouter | trinity-large-preview | `arcee-ai/trinity-large-preview:free` | 128K tokens | — | — |
| HuggingFace | Llama 3.3 70B | `meta-llama/Llama-3.3-70B-Instruct` | 128K tokens | — | — |
| Vertex AI (historical) | Gemini 2.5 Pro | `gemini-2.5-pro` | 1M tokens | — | — |

**Note:** NVIDIA handles all years (2020+); Groq and Cloudflare are disabled. Extraction sends the full PDF text (no truncation), unlike classification which caps at 6,000 chars.

**Total pending extraction: 92 rows.** Already extracted: 5,779 rows (as of 2026-04-01).


## MLflow Experiment Tracking

Extraction runs are tracked with MLflow, using Supabase Postgres as the backend store. This means experiment history persists across environments (local, GHA, Cloud Run) without a separate MLflow server.

**To browse experiments locally:**

```bash
bash experiments/mlflow/start_local.sh
# Opens UI at http://localhost:5000
```

Each extraction run logs: model name, limit, pending count, extracted count, errors, total chars, avg chars, and estimated cost. The full extraction prompt is saved as an artifact.

## Frontend

The **asylum-viewer** (`asylum-viewer/`) is a Next.js app deployed on Vercel that provides a searchable, filterable interface for browsing asylum cases. Column filters are type-specific: binary dropdowns for status fields, numeric thresholds for counts, tri-state (Yes/No/null) for boolean fields, and text search for everything else.

![Frontend Preview](assets/frontend_preview.png)

## Opinion Length Distribution

![Char Count Distribution](assets/char_count_distribution.png)

## RAG: similar-case search + Q&A chat

`rag_api/` exposes a Retrieval-Augmented Generation chatbot over the same asylum corpus.
The chat panel lives on the right side of `/cases` in the asylum-viewer (Vercel) and calls
the FastAPI backend on Render free tier. All inference goes through NVIDIA NIM free-tier
models — no GCP, no paid services. See [`design-and-evaluation.md`](design-and-evaluation.md)
for the full design rationale and the latest eval numbers.

### Architecture (RAG layer)

```
                       browser
                          │
              https://asylum-viewer.vercel.app/cases
                          ▼
       asylum-viewer (Next.js · Vercel)        ┐
         /cases + chat panel                    │ proxies POST /api/rag/chat
                                                │ through to $RAG_API_URL
                                                ▼
       rag-api (FastAPI · Render free tier)     ─ data/index.faiss   (Git LFS)
         POST /chat                              ─ data/metadata.parquet (Git LFS)
         POST /search
         GET  /health
                          │
                          ▼
       NVIDIA NIM (free tier, single API key)
         embed:  nvidia/llama-nemotron-embed-1b-v2    (2048-dim, 2048-tok)
         rerank: nvidia/llama-nemotron-rerank-1b-v2
         gen:    meta/llama-3.3-70b-instruct
```

### Run ingest locally

```bash
set -a && source .env && set +a
source ninthc/bin/activate

# Embed the 30 curated cases (~30s download + ~30s NVIDIA embedding)
python3 pipeline/rag_ingest.py --source Publications/sample_30_cases.csv

# Smoke check: index size
python3 -c "import faiss; print(faiss.read_index('data/index.faiss').ntotal)"

# Commit (Git LFS will upload the binary)
git add .gitattributes data/index.faiss data/metadata.parquet
git commit -m "rag: ingest" && git push
```

### Run evaluation

```bash
# Against a deployed RAG API (or replace with http://127.0.0.1:8000 for local)
python3 evaluation/run_eval.py --against https://rag-api-xxx.onrender.com
```

Outputs:
- `evaluation/results/<date>.json` — full per-question results
- `evaluation/results/latest.json` — same content, named for the chart workflow
- `evaluation/results/latest.png` — 3-panel summary chart

### Public deployment

| Component | Host         | URL pattern                                       |
|-----------|--------------|---------------------------------------------------|
| Frontend  | Vercel       | `https://asylum-viewer.vercel.app/cases`          |
| Backend   | Render free  | `https://rag-api-<name>.onrender.com/health`      |
| Vectors   | Git LFS in repo | `data/index.faiss` + `data/metadata.parquet`   |

Render free tier sleeps after 15 min idle; first request after sleep takes ~30 s
(documented in the chat UI's error path).

See [`deployed.md`](deployed.md) for the live URLs and [`ai-tooling.md`](ai-tooling.md)
for how Claude Code was used during development.
