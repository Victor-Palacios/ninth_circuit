# Keyword pre-filter evaluation

- Asylum-classified opinions: **6263** (text extracted for 6263; download failed for 0; under 500 chars of text for 0)
- Non-asylum opinions: 17519 in total; random sample of **2000** (text extracted for 1984)
- Opinions with under 500 chars of text are never skipped by the filter, so they are excluded from both rates.

| Variant | Description | Recall on asylum-classified (must be 100%) | Missed | Skip rate on non-asylum sample |
|---|---|---|---|---|
| `v1_first6000_raw` | v1 keywords, first 6,000 chars (what the model sees), raw text | 97.1579% | 178 | 96.3% |
| `v1_full_raw` | v1 keywords, full text, raw | 97.5092% | 156 | 93.0% |
| `v1_full_normalized` | v1 keywords, full text, hyphenated line breaks joined | 97.5092% | 156 | 93.0% |

## Keyword frequency (`v1_full_normalized`)

| Keyword | % of asylum-classified containing it | % of non-asylum sample containing it |
|---|---|---|
| `torture` | 87.4% | 0.9% |
| `withholding` | 87.2% | 1.7% |
| `asylum` | 81.3% | 0.7% |
| `cat` | 78.3% | 0.2% |
| `persecut` | 62.4% | 0.3% |
| `1158` | 21.8% | 4.4% |
| `1231(b)(3)` | 11.6% | 0.1% |
| `refugee` | 3.2% | 0.5% |
| `1231 (b)(3)` | 0.0% | 0.0% |

Asylum-classified opinions that matched exactly one keyword (most fragile): 161 — `asylum` 88, `torture` 21, `withholding` 19, `persecut` 13, `cat` 8, `1158` 6, `refugee` 5, `1231(b)(3)` 1
