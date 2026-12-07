# Follow-up review materials

Everything used to pick labels for the coders' follow-up rounds. See section 7 of
`../../paper/draft.md` for the protocol.

| Path | What |
|---|---|
| `codebook.md` | The 11 feature definitions given to the advocates and judge |
| `text/` | Opinion texts (pdftotext -layout), one per case |
| `<coder>/method_a_items.json` | Method A candidates: labels where Llama or Mistral disagrees with the coder (`../build_discrepancies.py --rule any --models llama,mistral`) |
| `<coder>/brief_*.md`, `verdicts.csv`, `verdict_report.md` | Method A advocates' briefs and the judge's rulings |
| `<coder>/method_b_items.json` | Method B candidates: labels where all three models disagree (`--rule all --models llama,mistral,nemotron`) |
| `<coder>/method_b_decisions.csv` | Method B review of each candidate against the opinion text: flag, judgment call, or not flagged |
| `noel/method_a_verdicts.csv` | Noel's round-1 rulings (Oct 2026). The round-1 briefs were not kept; the ruling for each item is reconstructed from the judge's report, and the reasoning for the 10 nominated items is in `../results/adjudication.csv` |

Item ids follow the labels file's row order and the features in alphabetical order, so
rebuilding a candidate list gives the same ids. Noel's Method A ids match round 1.
