# Experiment 1 — sweep results

- **Scored:** 2026-12-07 21:27 UTC
- **Commit:** `0414d26efbab` (this SHA pins the exact prompt + feature definitions)
- **Cases:** 30    **Models:** 3    **Gold standard:** present


## Model health (per full sweep)

| model | calls | errors | error_rate | mean_latency_ms |
| --- | --- | --- | --- | --- |
| meta/llama-3.3-70b-instruct | 30 | 0 | 0.0 | 351243 |
| mistralai/mistral-large-3-675b-instruct-2512 | 30 | 0 | 0.0 | 13433 |
| nvidia/nemotron-3-ultra-550b-a55b | 30 | 2 | 0.067 | 42888 |


## Accuracy vs. human gold standard (per model × feature)

| model | feature | n | tp | fp | fn | tn | accuracy | precision | recall | f1 | cohen_kappa |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| meta/llama-3.3-70b-instruct | CAT_requested | 30 | 18 | 4 | 1 | 7 | 0.833 | 0.818 | 0.947 | 0.878 | 0.619 |
| meta/llama-3.3-70b-instruct | asylum_requested | 30 | 13 | 5 | 2 | 10 | 0.767 | 0.722 | 0.867 | 0.788 | 0.533 |
| meta/llama-3.3-70b-instruct | bars_one_year_deadline_missed | 30 | 0 | 2 | 0 | 28 | 0.933 | 0.0 | 0.0 | 0.0 | 0.0 |
| meta/llama-3.3-70b-instruct | credibility_finding | 30 | 8 | 2 | 0 | 20 | 0.933 | 0.8 | 1.0 | 0.889 | 0.842 |
| meta/llama-3.3-70b-instruct | nexus_requirement_met | 30 | 0 | 3 | 1 | 26 | 0.867 | 0.0 | 0.0 | 0.0 | -0.053 |
| meta/llama-3.3-70b-instruct | past_persecution_death_threats | 30 | 7 | 2 | 1 | 20 | 0.9 | 0.778 | 0.875 | 0.824 | 0.754 |
| meta/llama-3.3-70b-instruct | past_persecution_physical_violence | 30 | 10 | 3 | 0 | 17 | 0.9 | 0.769 | 1.0 | 0.87 | 0.791 |
| meta/llama-3.3-70b-instruct | persecutor_nongovernmental_actor | 30 | 13 | 2 | 0 | 15 | 0.933 | 0.867 | 1.0 | 0.929 | 0.867 |
| meta/llama-3.3-70b-instruct | protected_ground_particular_social_group | 30 | 7 | 3 | 4 | 16 | 0.767 | 0.7 | 0.636 | 0.667 | 0.488 |
| meta/llama-3.3-70b-instruct | protected_ground_political_opinion | 30 | 5 | 3 | 1 | 21 | 0.867 | 0.625 | 0.833 | 0.714 | 0.63 |
| meta/llama-3.3-70b-instruct | withholding_requested | 30 | 16 | 5 | 1 | 8 | 0.8 | 0.762 | 0.941 | 0.842 | 0.577 |
| mistralai/mistral-large-3-675b-instruct-2512 | CAT_requested | 30 | 18 | 2 | 1 | 9 | 0.9 | 0.9 | 0.947 | 0.923 | 0.78 |
| mistralai/mistral-large-3-675b-instruct-2512 | asylum_requested | 30 | 13 | 2 | 2 | 13 | 0.867 | 0.867 | 0.867 | 0.867 | 0.733 |
| mistralai/mistral-large-3-675b-instruct-2512 | bars_one_year_deadline_missed | 30 | 0 | 1 | 0 | 29 | 0.967 | 0.0 | 0.0 | 0.0 | 0.0 |
| mistralai/mistral-large-3-675b-instruct-2512 | credibility_finding | 30 | 8 | 1 | 0 | 21 | 0.967 | 0.889 | 1.0 | 0.941 | 0.918 |
| mistralai/mistral-large-3-675b-instruct-2512 | nexus_requirement_met | 30 | 1 | 0 | 0 | 29 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| mistralai/mistral-large-3-675b-instruct-2512 | past_persecution_death_threats | 30 | 7 | 2 | 1 | 20 | 0.9 | 0.778 | 0.875 | 0.824 | 0.754 |
| mistralai/mistral-large-3-675b-instruct-2512 | past_persecution_physical_violence | 30 | 10 | 1 | 0 | 19 | 0.967 | 0.909 | 1.0 | 0.952 | 0.927 |
| mistralai/mistral-large-3-675b-instruct-2512 | persecutor_nongovernmental_actor | 30 | 12 | 2 | 1 | 15 | 0.9 | 0.857 | 0.923 | 0.889 | 0.798 |
| mistralai/mistral-large-3-675b-instruct-2512 | protected_ground_particular_social_group | 30 | 8 | 0 | 3 | 19 | 0.9 | 1.0 | 0.727 | 0.842 | 0.772 |
| mistralai/mistral-large-3-675b-instruct-2512 | protected_ground_political_opinion | 30 | 5 | 0 | 1 | 24 | 0.967 | 1.0 | 0.833 | 0.909 | 0.889 |
| mistralai/mistral-large-3-675b-instruct-2512 | withholding_requested | 30 | 15 | 3 | 2 | 10 | 0.833 | 0.833 | 0.882 | 0.857 | 0.658 |
| nvidia/nemotron-3-ultra-550b-a55b | CAT_requested | 28 | 17 | 3 | 1 | 7 | 0.857 | 0.85 | 0.944 | 0.895 | 0.674 |
| nvidia/nemotron-3-ultra-550b-a55b | asylum_requested | 28 | 14 | 3 | 0 | 11 | 0.893 | 0.824 | 1.0 | 0.903 | 0.786 |
| nvidia/nemotron-3-ultra-550b-a55b | bars_one_year_deadline_missed | 28 | 0 | 0 | 0 | 28 | 1.0 | 0.0 | 0.0 | 0.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | credibility_finding | 28 | 8 | 2 | 0 | 18 | 0.929 | 0.8 | 1.0 | 0.889 | 0.837 |
| nvidia/nemotron-3-ultra-550b-a55b | nexus_requirement_met | 28 | 1 | 0 | 0 | 27 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | past_persecution_death_threats | 28 | 6 | 2 | 2 | 18 | 0.857 | 0.75 | 0.75 | 0.75 | 0.65 |
| nvidia/nemotron-3-ultra-550b-a55b | past_persecution_physical_violence | 28 | 10 | 0 | 0 | 18 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | persecutor_nongovernmental_actor | 28 | 13 | 1 | 0 | 14 | 0.964 | 0.929 | 1.0 | 0.963 | 0.929 |
| nvidia/nemotron-3-ultra-550b-a55b | protected_ground_particular_social_group | 28 | 7 | 0 | 3 | 18 | 0.893 | 1.0 | 0.7 | 0.824 | 0.75 |
| nvidia/nemotron-3-ultra-550b-a55b | protected_ground_political_opinion | 28 | 4 | 0 | 1 | 23 | 0.964 | 1.0 | 0.8 | 0.889 | 0.868 |
| nvidia/nemotron-3-ultra-550b-a55b | withholding_requested | 28 | 16 | 4 | 0 | 8 | 0.857 | 0.8 | 1.0 | 0.889 | 0.696 |


## Per-model macro averages

| model | macro_accuracy | macro_f1 | macro_kappa |
| --- | --- | --- | --- |
| meta/llama-3.3-70b-instruct | 0.864 | 0.673 | 0.55 |
| mistralai/mistral-large-3-675b-instruct-2512 | 0.924 | 0.819 | 0.748 |
| nvidia/nemotron-3-ultra-550b-a55b | 0.929 | 0.818 | 0.835 |
