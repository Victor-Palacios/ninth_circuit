# Experiment 3 — all fields per call vs. one field per call

- **Scored:** 2026-12-30 16:04 UTC
- **Commit:** `94c46867f8b5`
- **Cases:** 30    **Models:** 3    **Runs:** [1, 2, 3]
- **Macro κ/F1 features** (≥6 gold positives): asylum_requested, withholding_requested, CAT_requested, protected_ground_political_opinion, protected_ground_particular_social_group, past_persecution_physical_violence, past_persecution_death_threats, persecutor_nongovernmental_actor, credibility_finding
- **Rare features** (raw counts only): bars_one_year_deadline_missed (0), nexus_requirement_met (1)
- Failed calls count as wrong answers (strict).


## Verdict vs. pre-registered decision rule

Adopt per-field only if Δaccuracy ≥ +0.03 with the 95% CI above 0, the failure rate is not worse, and the token multiplier is acceptable (human call).

- **minimaxai/minimax-m3.1-flash**: does NOT meet the accuracy/error criteria — Δaccuracy -0.006 [-0.043, +0.030], Δmacro-κ -0.015 [-0.115, +0.072]; failure rate not worse: yes; input tokens ×10.2.
- **nvidia/nemotron-3-ultra-550b-a55b**: does NOT meet the accuracy/error criteria — Δaccuracy +0.010 [-0.008, +0.028], Δmacro-κ +0.020 [-0.040, +0.074]; failure rate not worse: yes; input tokens ×10.3.
- **nvidia/nemotron-3.5-bolt-e4b**: does NOT meet the accuracy/error criteria — Δaccuracy -0.110 [-0.185, -0.031], Δmacro-κ -0.264 [-0.427, -0.101]; failure rate not worse: no; input tokens ×10.2.


## Paired difference (per_field − all), pooled over runs, case-bootstrap 95% CI

| model | metric | all | per_field | diff | ci95_lo | ci95_hi | runs | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | accuracy | 0.868 | 0.862 | -0.006 | -0.043 | 0.03 | 3 | 30 |
| minimaxai/minimax-m3.1-flash | macro_kappa | 0.666 | 0.651 | -0.015 | -0.115 | 0.072 | 3 | 30 |
| minimaxai/minimax-m3.1-flash | macro_f1 | 0.822 | 0.804 | -0.019 | -0.079 | 0.028 | 3 | 30 |
| nvidia/nemotron-3-ultra-550b-a55b | accuracy | 0.928 | 0.938 | 0.01 | -0.008 | 0.028 | 3 | 30 |
| nvidia/nemotron-3-ultra-550b-a55b | macro_kappa | 0.803 | 0.823 | 0.02 | -0.04 | 0.074 | 3 | 30 |
| nvidia/nemotron-3-ultra-550b-a55b | macro_f1 | 0.889 | 0.897 | 0.008 | -0.04 | 0.04 | 3 | 30 |
| nvidia/nemotron-3.5-bolt-e4b | accuracy | 0.766 | 0.656 | -0.11 | -0.185 | -0.031 | 3 | 30 |
| nvidia/nemotron-3.5-bolt-e4b | macro_kappa | 0.555 | 0.291 | -0.264 | -0.427 | -0.101 | 3 | 30 |
| nvidia/nemotron-3.5-bolt-e4b | macro_f1 | 0.763 | 0.605 | -0.158 | -0.251 | -0.07 | 3 | 30 |


## Headline metrics per arm (mean ± sd over runs)

| model | mode | accuracy | accuracy_answered | macro_kappa | macro_f1 | fp | fn | failed | pred_true_rate | runs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | all | 0.868 ± 0.005 | 0.868 ± 0.005 | 0.666 ± 0.008 | 0.822 ± 0.007 | 38.0 ± 1.0 | 5.7 ± 0.6 | 0.0 ± 0.0 | 0.425 ± 0.002 | 3 |
| minimaxai/minimax-m3.1-flash | per_field | 0.862 ± 0.008 | 0.862 ± 0.008 | 0.651 ± 0.025 | 0.804 ± 0.019 | 38.0 ± 1.7 | 7.7 ± 1.2 | 0.0 ± 0.0 | 0.419 ± 0.005 | 3 |
| nvidia/nemotron-3-ultra-550b-a55b | all | 0.928 ± 0.012 | 0.928 ± 0.012 | 0.803 ± 0.035 | 0.889 ± 0.022 | 15.7 ± 3.1 | 8.0 ± 2.6 | 0.0 ± 0.0 | 0.350 ± 0.013 | 3 |
| nvidia/nemotron-3-ultra-550b-a55b | per_field | 0.938 ± 0.003 | 0.938 ± 0.003 | 0.823 ± 0.011 | 0.897 ± 0.007 | 11.7 ± 0.6 | 8.7 ± 0.6 | 0.0 ± 0.0 | 0.336 ± 0.000 | 3 |
| nvidia/nemotron-3.5-bolt-e4b | all | 0.766 ± 0.014 | 0.792 ± 0.013 | 0.555 ± 0.032 | 0.763 ± 0.014 | 74.0 ± 5.2 | 3.3 ± 2.3 | 11.0 ± 11.0 | 0.541 ± 0.021 | 3 |
| nvidia/nemotron-3.5-bolt-e4b | per_field | 0.655 ± 0.026 | 0.788 ± 0.008 | 0.291 ± 0.041 | 0.605 ± 0.020 | 84.0 ± 5.6 | 29.7 ± 3.5 | 55.7 ± 11.2 | 0.492 ± 0.012 | 3 |


## Exact McNemar per run (paired case × feature decisions)

| model | run | pairs | only_all_correct | only_per_field_correct | mcnemar_p |
| --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | 1 | 330 | 13 | 15 | 0.8506 |
| minimaxai/minimax-m3.1-flash | 2 | 330 | 16 | 12 | 0.5716 |
| minimaxai/minimax-m3.1-flash | 3 | 330 | 15 | 11 | 0.5572 |
| nvidia/nemotron-3-ultra-550b-a55b | 1 | 330 | 5 | 12 | 0.1435 |
| nvidia/nemotron-3-ultra-550b-a55b | 2 | 330 | 5 | 10 | 0.3018 |
| nvidia/nemotron-3-ultra-550b-a55b | 3 | 330 | 5 | 3 | 0.7266 |
| nvidia/nemotron-3.5-bolt-e4b | 1 | 330 | 67 | 26 | 0.0 |
| nvidia/nemotron-3.5-bolt-e4b | 2 | 330 | 49 | 18 | 0.0002 |
| nvidia/nemotron-3.5-bolt-e4b | 3 | 330 | 64 | 27 | 0.0001 |


## Cost and reliability

| model | mode | calls | prompt_tokens_per_case | completion_tokens_per_case | mean_case_latency_s | final_failed_calls | attempts | parse_error_rate | api_error_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | all | 90 | 10719 | 475 | 21.6 | 0 | 90 | 0.0 | 0.0 |
| minimaxai/minimax-m3.1-flash | per_field | 990 | 109558 | 501 | 48.2 | 0 | 993 | 0.002 | 0.0 |
| nvidia/nemotron-3-ultra-550b-a55b | all | 90 | 12498 | 1990 | 7.1 | 0 | 91 | 0.0 | 0.011 |
| nvidia/nemotron-3-ultra-550b-a55b | per_field | 990 | 128346 | 6708 | 36.2 | 0 | 1003 | 0.0 | 0.013 |
| nvidia/nemotron-3.5-bolt-e4b | all | 90 | 12154 | 508 | 7.3 | 3 | 101 | 0.139 | 0.0 |
| nvidia/nemotron-3.5-bolt-e4b | per_field | 990 | 124443 | 458 | 29.6 | 167 | 1527 | 0.461 | 0.0 |


## Cross-field consistency violations (count of case-runs)

Per-field calls cannot see their other answers; this checks whether that produces contradictory combinations. The human-gold row is the baseline.

| source | case_runs | one_year_bar_without_asylum | nexus_without_asylum_or_withholding | protected_ground_without_asylum_or_withholding |
| --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash / all | 90 | 0 | 0 | 0 |
| minimaxai/minimax-m3.1-flash / per_field | 90 | 0 | 0 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b / all | 90 | 0 | 0 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b / per_field | 90 | 0 | 0 | 0 |
| nvidia/nemotron-3.5-bolt-e4b / all | 87 | 0 | 3 | 3 |
| nvidia/nemotron-3.5-bolt-e4b / per_field | 34 | 0 | 0 | 0 |
| human gold | 30 | 0 | 0 | 3 |


## Rare features — raw counts summed over runs

| model | mode | feature | tp | fp | fn | tn | failed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | all | bars_one_year_deadline_missed | 0 | 3 | 0 | 87 | 0 |
| minimaxai/minimax-m3.1-flash | all | nexus_requirement_met | 2 | 4 | 1 | 83 | 0 |
| minimaxai/minimax-m3.1-flash | per_field | bars_one_year_deadline_missed | 0 | 0 | 0 | 90 | 0 |
| minimaxai/minimax-m3.1-flash | per_field | nexus_requirement_met | 0 | 1 | 3 | 86 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b | all | bars_one_year_deadline_missed | 0 | 0 | 0 | 90 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b | all | nexus_requirement_met | 3 | 0 | 0 | 87 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b | per_field | bars_one_year_deadline_missed | 0 | 0 | 0 | 90 | 0 |
| nvidia/nemotron-3-ultra-550b-a55b | per_field | nexus_requirement_met | 3 | 0 | 0 | 87 | 0 |
| nvidia/nemotron-3.5-bolt-e4b | all | bars_one_year_deadline_missed | 0 | 9 | 0 | 81 | 3 |
| nvidia/nemotron-3.5-bolt-e4b | all | nexus_requirement_met | 3 | 46 | 0 | 41 | 3 |
| nvidia/nemotron-3.5-bolt-e4b | per_field | bars_one_year_deadline_missed | 0 | 18 | 0 | 72 | 9 |
| nvidia/nemotron-3.5-bolt-e4b | per_field | nexus_requirement_met | 0 | 38 | 3 | 49 | 13 |


## Per-feature (mean over runs; descriptive only, n=30)

| model | feature | accuracy_all | accuracy_per_field | f1_all | f1_per_field | cohen_kappa_all | cohen_kappa_per_field |
| --- | --- | --- | --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | CAT_requested | 0.8 | 0.9 | 0.857 | 0.923 | 0.534 | 0.78 |
| minimaxai/minimax-m3.1-flash | asylum_requested | 0.8 | 0.767 | 0.833 | 0.811 | 0.6 | 0.533 |
| minimaxai/minimax-m3.1-flash | bars_one_year_deadline_missed | 0.967 | 1.0 | 0.0 | 0.0 | 0.0 | 1.0 |
| minimaxai/minimax-m3.1-flash | credibility_finding | 0.867 | 0.9 | 0.8 | 0.842 | 0.706 | 0.772 |
| minimaxai/minimax-m3.1-flash | nexus_requirement_met | 0.944 | 0.956 | 0.389 | 0.0 | 0.364 | -0.011 |
| minimaxai/minimax-m3.1-flash | past_persecution_death_threats | 0.945 | 0.867 | 0.902 | 0.752 | 0.863 | 0.661 |
| minimaxai/minimax-m3.1-flash | past_persecution_physical_violence | 0.811 | 0.722 | 0.779 | 0.706 | 0.628 | 0.483 |
| minimaxai/minimax-m3.1-flash | persecutor_nongovernmental_actor | 0.9 | 0.767 | 0.897 | 0.788 | 0.802 | 0.553 |
| minimaxai/minimax-m3.1-flash | protected_ground_particular_social_group | 0.833 | 0.789 | 0.762 | 0.717 | 0.634 | 0.548 |
| minimaxai/minimax-m3.1-flash | protected_ground_political_opinion | 0.867 | 0.889 | 0.714 | 0.757 | 0.63 | 0.687 |
| minimaxai/minimax-m3.1-flash | withholding_requested | 0.811 | 0.922 | 0.857 | 0.936 | 0.594 | 0.838 |
| nvidia/nemotron-3-ultra-550b-a55b | CAT_requested | 0.867 | 0.878 | 0.9 | 0.908 | 0.701 | 0.727 |
| nvidia/nemotron-3-ultra-550b-a55b | asylum_requested | 0.867 | 0.878 | 0.88 | 0.891 | 0.733 | 0.755 |
| nvidia/nemotron-3-ultra-550b-a55b | bars_one_year_deadline_missed | 1.0 | 1.0 | 0.0 | 0.0 | 1.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | credibility_finding | 0.9 | 0.956 | 0.842 | 0.924 | 0.772 | 0.893 |
| nvidia/nemotron-3-ultra-550b-a55b | nexus_requirement_met | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | past_persecution_death_threats | 0.889 | 0.922 | 0.795 | 0.844 | 0.719 | 0.793 |
| nvidia/nemotron-3-ultra-550b-a55b | past_persecution_physical_violence | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| nvidia/nemotron-3-ultra-550b-a55b | persecutor_nongovernmental_actor | 0.944 | 0.956 | 0.938 | 0.952 | 0.888 | 0.911 |
| nvidia/nemotron-3-ultra-550b-a55b | protected_ground_particular_social_group | 0.878 | 0.9 | 0.799 | 0.842 | 0.717 | 0.772 |
| nvidia/nemotron-3-ultra-550b-a55b | protected_ground_political_opinion | 0.978 | 0.933 | 0.939 | 0.8 | 0.926 | 0.762 |
| nvidia/nemotron-3-ultra-550b-a55b | withholding_requested | 0.889 | 0.9 | 0.909 | 0.914 | 0.769 | 0.795 |
| nvidia/nemotron-3.5-bolt-e4b | CAT_requested | 0.867 | 0.578 | 0.904 | 0.603 | 0.692 | 0.185 |
| nvidia/nemotron-3.5-bolt-e4b | asylum_requested | 0.756 | 0.567 | 0.8 | 0.661 | 0.511 | 0.133 |
| nvidia/nemotron-3.5-bolt-e4b | bars_one_year_deadline_missed | 0.9 | 0.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| nvidia/nemotron-3.5-bolt-e4b | credibility_finding | 0.778 | 0.856 | 0.706 | 0.787 | 0.551 | 0.686 |
| nvidia/nemotron-3.5-bolt-e4b | nexus_requirement_met | 0.489 | 0.544 | 0.116 | 0.0 | 0.056 | -0.066 |
| nvidia/nemotron-3.5-bolt-e4b | past_persecution_death_threats | 0.722 | 0.622 | 0.658 | 0.499 | 0.467 | 0.236 |
| nvidia/nemotron-3.5-bolt-e4b | past_persecution_physical_violence | 0.744 | 0.4 | 0.724 | 0.341 | 0.519 | -0.141 |
| nvidia/nemotron-3.5-bolt-e4b | persecutor_nongovernmental_actor | 0.656 | 0.756 | 0.716 | 0.766 | 0.359 | 0.525 |
| nvidia/nemotron-3.5-bolt-e4b | protected_ground_particular_social_group | 0.878 | 0.678 | 0.853 | 0.613 | 0.751 | 0.344 |
| nvidia/nemotron-3.5-bolt-e4b | protected_ground_political_opinion | 0.833 | 0.644 | 0.669 | 0.36 | 0.564 | 0.14 |
| nvidia/nemotron-3.5-bolt-e4b | withholding_requested | 0.8 | 0.767 | 0.84 | 0.811 | 0.579 | 0.511 |


## Evidence quotes on predicted-true answers

`verbatim` = exact match after normalising case/punctuation/whitespace; `near` = ≥80% of 30-char chunks found; `not_found` = likely paraphrased or fabricated.

| model | mode | near | not_found | verbatim |
| --- | --- | --- | --- | --- |
| minimaxai/minimax-m3.1-flash | all | 0.05 | 0.071 | 0.879 |
| minimaxai/minimax-m3.1-flash | per_field | 0.039 | 0.053 | 0.908 |
| nvidia/nemotron-3-ultra-550b-a55b | all | 0.101 | 0.075 | 0.824 |
| nvidia/nemotron-3-ultra-550b-a55b | per_field | 0.135 | 0.063 | 0.802 |
| nvidia/nemotron-3.5-bolt-e4b | all | 0.073 | 0.008 | 0.919 |
| nvidia/nemotron-3.5-bolt-e4b | per_field | 0.048 | 0.02 | 0.931 |
