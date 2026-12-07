# Experiment 2 — human labels

| File | Purpose |
|---|---|
| `Asylum_Experiment_2_noel.xlsx` | Noel's original labeling spreadsheet (raw, unedited) |
| `Asylum_Experiment_2_stephanie.xlsx` | Stephanie's labeling spreadsheet (second labeler, raw, unedited) |
| `labels_stephanie.csv` | Stephanie's labels in the same CSV layout (made with `../import_labels.py`) |
| `annotator_comparison.md` | Noel vs Stephanie vs each model: agreement, Cohen's kappa, where the humans disagree (from `../compare_annotators.py`) |
| `annotator_agreement.csv` | The same scores per (pair, feature) |
| `annotator_disagreements.csv` | Every cell where Noel (adjudicated) and Stephanie differ, with each model's answer and which human the models side with |
| `labels_noel.csv` | Noel's labels as CSV: `link`, the 11 features (`true`/`false`), a `<feature>_evidence` column after each, `time`, `notes` |
| `labels.csv` | Gold standard read by [`../../experiment_01/score.py`](../../experiment_01/score.py): Noel's labels after adjudication (see below) |
| `Noel_Follow_Up_Questions.xlsx` | Noel's answers (Dec 2026) to 10 labels the adversarial review flagged, with his reasoning and review times |
| `Stephanie_Follow_Up_Questions.xlsx` | Follow-up sheet for Stephanie (Dec 2026): 21 of her labels to re-check, made by `../make_followup_sheet.py` from `../review/stephanie/followup_sheet.json`. Blank until she returns it |
| `Noel_Follow_Up_Questions_Round_2.xlsx` | Noel's second follow-up (Dec 2026): 10 labels the first round did not include, from `../review/noel/followup_sheet_round2.json`. Blank until he returns it |
| `adjudication.csv` | One row per flagged label: Noel's original, the suggested change, his call, the final gold value, his reasoning |

## Adjudication (December 2026)

The adversarial review flagged 10 of Noel's labels where the models disagreed with him and the opinion text seemed to support the models. Noel reviewed each one. Where he agreed, `labels.csv` takes the suggested value (and the quoted evidence); where he disagreed, his original label stands as the final call. `labels_noel.csv` keeps his original labels unchanged.

- Agreed, changed (7): Oscar v. Bondi `credibility_finding`; Guevara-Serrano `credibility_finding`; Orozco-Lopez `credibility_finding`; Ramirez-Cordova `protected_ground_particular_social_group`; Margosyan `past_persecution_physical_violence`; 24-2787 `credibility_finding`; Avila-Arias `credibility_finding`. All are false → true.
- Disagreed, kept (3): Oscar v. Bondi `protected_ground_particular_social_group` (true); Salguero Sosa `CAT_requested` (true); Li `credibility_finding` (false).

## Second labeler (December 2026)

Stephanie labeled the same 30 cases independently, without seeing Noel's labels or any model's output. Her labels are kept separate in `labels_stephanie.csv`; `labels.csv` (the gold standard) is still Noel's adjudicated labels. `compare_annotators.py` measures how far the two humans agree with each other and how each model compares with each of them. The sweep workflow re-runs it after every scoring run.

Second follow-up round (December 2026). Labels were nominated by two methods, and each coder's sheet is the union of both:
- **Method A** is the adversarial review used for Noel's first round. Candidates are labels where Llama or Mistral disagrees; a label is nominated when the judge rules for the models.
- **Method B** takes labels where all three models disagree; each is checked against the opinion and nominated as a flag or a judgment call.

Both methods pick labels from the models' answers alone, so neither sheet reveals the other coder's labels, and neither mentions the models.

Results:
- **Noel:** method A gave his first round's 10. Method B gives 20, the same 10 plus 10 new ones, which make up his round-2 sheet.
- **Stephanie:** 18 from method A and 17 from method B, with 14 in both, for 21 in total.

The overlap is in `../review/overlap.md`. Every sheet has a link to each opinion's PDF, and the build checks that each link returns a PDF.

Each additional labeler gets their own `labels_<name>.csv` (`python Publications/experiment_02/import_labels.py SHEET.xlsx NAME`); `labels.csv` holds the final adjudicated labels.
