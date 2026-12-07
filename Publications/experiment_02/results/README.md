# Experiment 2 — human labels

| File | Purpose |
|---|---|
| `Asylum_Experiment_2_noel.xlsx` | Noel's original labeling spreadsheet (raw, unedited) |
| `labels_noel.csv` | Noel's labels as CSV: `link`, the 11 features (`true`/`false`), a `<feature>_evidence` column after each, `time`, `notes` |
| `labels.csv` | Gold standard read by [`../../experiment_01/score.py`](../../experiment_01/score.py): Noel's labels after adjudication (see below) |
| `Noel_Follow_Up_Questions.xlsx` | Noel's answers (Dec 2026) to 10 labels the adversarial review flagged, with his reasoning and review times |
| `adjudication.csv` | One row per flagged label: Noel's original, the suggested change, his call, the final gold value, his reasoning |

## Adjudication (December 2026)

The adversarial review flagged 10 of Noel's labels where the models disagreed with him and the opinion text seemed to support the models. Noel reviewed each one. Where he agreed, `labels.csv` takes the suggested value (and the quoted evidence); where he disagreed, his original label stands as the final call. `labels_noel.csv` keeps his original labels unchanged.

- Agreed, changed (7): Oscar v. Bondi `credibility_finding`; Guevara-Serrano `credibility_finding`; Orozco-Lopez `credibility_finding`; Ramirez-Cordova `protected_ground_particular_social_group`; Margosyan `past_persecution_physical_violence`; 24-2787 `credibility_finding`; Avila-Arias `credibility_finding`. All are false → true.
- Disagreed, kept (3): Oscar v. Bondi `protected_ground_particular_social_group` (true); Salguero Sosa `CAT_requested` (true); Li `credibility_finding` (false).

Each additional labeler gets their own `labels_<name>.csv`; `labels.csv` holds the final adjudicated labels.
