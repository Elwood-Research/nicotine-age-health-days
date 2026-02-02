# Results Summary

## Analytic sample

- Cycles pooled: D, E, F, G (n_cycles=4)
- Analytic base (after exposure + covariates): n=16,628

## Primary models (survey-weighted WLS with PSU-clustered SE)

### Physically unhealthy days

- Model n=16,602
- Nicotine main effect (at centered age): beta=1.115 (95% CI 0.920, 1.309), p=2.59e-29
- Age-by-nicotine interaction: beta=0.024 (95% CI 0.002, 0.047), p=0.0328

### Mentally unhealthy days

- Model n=16,599
- Nicotine main effect (at centered age): beta=1.755 (95% CI 1.382, 2.128), p=3.03e-20
- Age-by-nicotine interaction: beta=-0.010 (95% CI -0.017, -0.003), p=0.00555

## Data quality rules applied

- Continuous outlier rule: removed observations with |z| > 4 for age, poverty income ratio, and the outcome within each outcome model.
- Categorical rule: excluded race/ethnicity and education levels with <5% weighted membership.
