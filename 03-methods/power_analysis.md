# Power / Precision Considerations

## Context
This is a pooled, cross-sectional NHANES analysis (2005-2012) with complex survey design. Formal power for an interaction term in a weighted, clustered setting depends on the effective sample size (design effects) and the distribution of both outcomes and exposures.

## Approach
We focus on precision and detectable interaction magnitudes rather than a single power calculation.

- Interaction of interest: whether the nicotine-associated difference in unhealthy days changes with age.
- Practical interpretation: change in the nicotine-associated difference per 10 years of age.

## Expected sample size
Final analytic sample size will be determined empirically after applying:
- adult restriction
- non-missing exposure, outcomes, covariates
- required survey design variables
- outlier and small-cell exclusions

## Interpreting interaction magnitudes
Because outcomes are bounded 0-30 and often skewed, a small interaction on the per-year scale can still be meaningful. We will summarize interaction effects as:
- change in predicted unhealthy-day difference per 10-year age increase
- predicted differences at representative ages

## Practical thresholding
CDC Healthy Days measures are commonly interpreted with thresholds such as frequent mental distress (14+ mentally unhealthy days). While our primary outcomes are continuous counts, we will contextualize estimated differences in days with this scale in mind.

## Post-hoc precision reporting
We will report:
- weighted analytic sample size per outcome model
- effective sample considerations (clustered SE)
- confidence interval width for interaction terms
