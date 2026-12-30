# Case-level bootstrap intervals

10,000 resamples of the 30 cases (seed 20261207). Pooled over all 11 features.

| pair | agreement | 95% CI | pooled kappa | 95% CI |
|---|---|---|---|---|
| Noel (original) vs Stephanie | 0.897 | 0.855 to 0.939 | 0.769 | 0.685 to 0.850 |
| Noel (adjudicated) vs Stephanie | 0.906 | 0.867 to 0.942 | 0.792 | 0.715 to 0.868 |
| Llama 3.3 70B vs Noel (adjudicated) | 0.864 | 0.800 to 0.918 | 0.706 | 0.564 to 0.827 |
| Llama 3.3 70B vs Stephanie | 0.848 | 0.788 to 0.900 | 0.679 | 0.550 to 0.786 |
| Mistral Large 3 vs Noel (adjudicated) | 0.924 | 0.888 to 0.958 | 0.829 | 0.741 to 0.901 |
| Mistral Large 3 vs Stephanie | 0.915 | 0.879 to 0.948 | 0.813 | 0.737 to 0.884 |
| Nemotron 3 Ultra vs Noel (adjudicated) | 0.93 | 0.897 to 0.961 | 0.845 | 0.771 to 0.909 |
| Nemotron 3 Ultra vs Stephanie | 0.909 | 0.870 to 0.945 | 0.802 | 0.726 to 0.876 |

## Differences in pooled kappa

Share > 0 is the fraction of resamples in which the first figure is higher.

| comparison | difference | 95% CI | share > 0 |
|---|---|---|---|
| Llama 3.3 70B vs Stephanie minus Noel vs Stephanie | -0.114 | -0.262 to 0.011 | 3.9% |
| Llama 3.3 70B vs Noel minus Noel vs Stephanie | -0.086 | -0.239 to 0.045 | 11.5% |
| Mistral Large 3 vs Stephanie minus Noel vs Stephanie | +0.021 | -0.056 to 0.105 | 68.1% |
| Mistral Large 3 vs Noel minus Noel vs Stephanie | +0.037 | -0.028 to 0.099 | 87.2% |
| Nemotron 3 Ultra vs Stephanie minus Noel vs Stephanie | +0.010 | -0.065 to 0.100 | 57.9% |
| Nemotron 3 Ultra vs Noel minus Noel vs Stephanie | +0.053 | -0.004 to 0.114 | 96.4% |
| Nemotron vs Noel minus Mistral vs Noel | +0.016 | -0.040 to 0.073 | 71.3% |
| Nemotron vs Stephanie minus Mistral vs Stephanie | -0.011 | -0.071 to 0.056 | 37.0% |
| Mistral vs Noel minus Llama vs Noel | +0.123 | 0.018 to 0.258 | 99.1% |
| Mistral vs Stephanie minus Llama vs Stephanie | +0.135 | 0.031 to 0.267 | 99.7% |
