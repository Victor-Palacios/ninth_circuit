# Appendix: Nemotron run-to-run stability

Three runs with identical prompt and settings (temperature 0, JSON mode). Run 1 is the main sweep; runs 2 and 3 were made with `extract_features.py --repeat N`.

- Labels identical in all three runs: **323 of 330** (97.9%); opinions with at least one changed label: 5 of 30.
- Fleiss' kappa across the three runs: 0.969.
- Evidence quote word-for-word identical in all three runs: 244 of 330 (73.9%).

## Between runs

| pair | agreement | kappa |
|---|---|---|
| run 1 vs run 2 | 0.991 | 0.98 |
| run 1 vs run 3 | 0.979 | 0.954 |
| run 2 vs run 3 | 0.988 | 0.974 |


## Each run against the coders

| run | labels true | vs Noel (adjudicated): agreement | vs Noel (adjudicated): kappa | vs Stephanie: agreement | vs Stephanie: kappa |
|---|---|---|---|---|---|
| 1 | 117 | 0.93 | 0.845 | 0.909 | 0.802 |
| 2 | 118 | 0.933 | 0.852 | 0.912 | 0.809 |
| 3 | 120 | 0.933 | 0.853 | 0.918 | 0.823 |


## Changed labels per feature

| feature | labels |
|---|---|
| asylum_requested | 1 |
| withholding_requested | 1 |
| CAT_requested | 0 |
| protected_ground_political_opinion | 2 |
| protected_ground_particular_social_group | 0 |
| past_persecution_physical_violence | 1 |
| past_persecution_death_threats | 2 |
| persecutor_nongovernmental_actor | 0 |
| credibility_finding | 0 |
| bars_one_year_deadline_missed | 0 |
| nexus_requirement_met | 0 |


## Every changed label (1 = true)

| case | feature | run 1 | run 2 | run 3 |
|---|---|---|---|---|
| 23-3858-2025-04-23 | protected_ground_political_opinion | 0 | 1 | 1 |
| 23-3858-2025-04-23 | past_persecution_death_threats | 1 | 1 | 0 |
| 23-4420-2026-01-20 | protected_ground_political_opinion | 0 | 0 | 1 |
| 17-71346-2020-06-17 | past_persecution_death_threats | 0 | 0 | 1 |
| 20-71340-2021-05-10 | withholding_requested | 1 | 0 | 0 |
| 20-71340-2021-05-10 | past_persecution_physical_violence | 0 | 0 | 1 |
| 18-70505-2020-12-07 | asylum_requested | 0 | 1 | 1 |
