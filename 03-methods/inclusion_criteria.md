# Inclusion and Exclusion Criteria

## Inclusion
- Age 18 years or older.
- Completed interview with valid interview weight, PSU, and stratum.
- Non-missing exposure (recent nicotine use yes/no).
- Non-missing outcome for the specific model being fit (physical or mental unhealthy days).
- Non-missing core covariates (sex, race/ethnicity, education, poverty income ratio, survey cycle).

## Exclusion
- Non-substantive responses (e.g., refused/don't know) for exposure or outcomes are treated as missing and excluded.
- Outliers: observations with |z| > 4 for any continuous variable used in a given model (age, poverty income ratio, and the outcome).
- Categorical levels with <5% weighted membership are excluded from modeling (for stability of estimates).

## Notes
- Analyses are conducted separately for each outcome, so outcome-specific missingness affects the analytic sample for that outcome.
- All exclusions are tracked and displayed in the STROBE flow diagram.
