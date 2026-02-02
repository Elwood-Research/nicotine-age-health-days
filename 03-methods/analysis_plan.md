# Statistical Analysis Plan

## Overview
We estimate associations between recent nicotine use (yes/no) and the expected number of physically and mentally unhealthy days in the past 30 days, and test whether these associations vary across age (continuous).

## Survey design and pooling
- Cycles pooled: D, E, F, G (4 cycles).
- Weight: interview weight pooled as `WTINT2YR / 4`.
- Variance: cluster-robust standard errors clustered on PSU; PSU and stratum must be non-missing.

## Data preparation
- Restrict to adults (age >= 18).
- Recode non-substantive responses for exposure/outcomes to missing.
- Apply outlier removal for continuous variables: remove observations with |z| > 4.
- For categorical covariates, drop levels with <5% weighted membership.

## Primary models (additive scale)
For each outcome (physically unhealthy days; mentally unhealthy days), fit a survey-weighted linear regression model:

Outcome = NicotineUse + AgeCentered + (NicotineUse × AgeCentered) + Sex + Race/Ethnicity + Education + PovertyIncomeRatio + CycleIndicators

Primary test:
- Two-sided p-value for the NicotineUse × AgeCentered interaction term.

Reporting:
- Interaction coefficient with 95% CI.
- Predicted unhealthy days versus age for nicotine users vs non-users.
- Estimated nicotine-associated difference in predicted unhealthy days at selected ages.

## Sensitivity models
- Weighted Poisson regression with robust variance (same covariate set) to assess robustness to count distribution and skewness.

## Multiple outcomes / multiplicity
- Two primary outcomes are analyzed. We will report outcome-specific p-values and confidence intervals and interpret consistency across outcomes rather than rely on a single multiplicity-adjusted threshold.

## Planned figures and tables
- Weighted descriptive table by nicotine use status.
- Regression table for each outcome (main effects + interaction).
- Figure: predicted unhealthy days versus age by nicotine use group.
- STROBE flow diagram documenting exclusions.
