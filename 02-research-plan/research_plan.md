# Research Plan: Nicotine Use, Age, and Unhealthy Days (NHANES)

## Research question
Does age (continuous) modify the association between recent nicotine use (yes/no) and (1) physically unhealthy days and (2) mentally unhealthy days in the past 30 days?

## Data source and analytic window
- **Data source**: NHANES (cross-sectional, complex survey)
- **Cycles (pooled)**: 2005-2012 (D, E, F, G)
- **Rationale**: these cycles contain both CDC Healthy Days outcomes and a harmonized, locally documented nicotine-use-any indicator.

## Target population
- U.S. civilian non-institutionalized adults aged 18 years and older.

## Key constructs (human-readable)
### Exposure
- **Recent nicotine use (yes/no)**: any nicotine-containing product use in the past 5 days (includes combustible tobacco, smokeless tobacco, and nicotine replacement therapy products as asked).

### Effect modifier
- **Age (years)**: continuous; centered at the weighted mean age for interpretability.

### Outcomes
- **Physically unhealthy days (past 30 days)**: number of days physical health was not good (0-30).
- **Mentally unhealthy days (past 30 days)**: number of days mental health was not good (0-30).

### Core covariates (a priori)
Chosen to reduce confounding by sociodemographic factors strongly associated with both nicotine use and health-related quality of life.
- Sex
- Race/ethnicity
- Education
- Poverty income ratio
- Survey cycle indicator (to absorb secular trends across 2005-2012)

## Conceptual framework (DAG narrative)
Age and sociodemographic factors influence both nicotine use patterns and health-related quality of life. Nicotine use may increase short-term symptom burden through cardiopulmonary symptoms, pain/fatigue, sleep disruption, and neuroaffective/withdrawal pathways. Age may modify these pathways via baseline disease burden, physiological reserve, and reporting/reliability of symptom-day recall.

## Primary estimands and interaction interpretation
This study estimates how the expected number of unhealthy days differs between nicotine users and non-users *as a function of age*.

- **Additive-scale interaction (primary)**: In a weighted linear model, the age-by-nicotine interaction coefficient represents the change (per 1-year increase in age) in the nicotine-associated difference in expected unhealthy days.
- **Multiplicative-scale interaction (sensitivity)**: In a weighted count model (Poisson with robust variance), the interaction represents how the nicotine-associated rate ratio changes with age.

## Statistical analysis plan
### Descriptive statistics
- Weighted distributions of nicotine use, age, and outcomes.
- Weighted mean (and SE) unhealthy days by nicotine use.
- Visualize outcome distributions (zero mass, ceiling at 30).

### Primary models
For each outcome (physical; mental):

1) **Survey-weighted linear regression (WLS)** with cluster-robust SE by PSU:
  - outcome = nicotine + age + nicotine×age + covariates

2) **Effect visualization**:
  - predicted unhealthy days vs age for nicotine users vs non-users (with 95% CI bands)
  - marginal nicotine effect at selected ages (e.g., 25, 45, 65 years)

### Sensitivity analyses
- Weighted Poisson regression with robust SE (to assess robustness to skewed count outcomes).
- Alternative exposure definitions if feasible (e.g., current cigarette smoking vs any nicotine use).
- Alternate outcome summarization (e.g., total unhealthy days capped at 30).

## Survey design handling
- **Primary weight**: interview weight pooled across cycles (`WTINT2YR` divided by 4 cycles).
- **Design variables**: PSU and strata included via robust covariance estimation clustered on PSU; strata will be retained for descriptive tabulations.

## Data processing rules (quality gates)
- **Outliers (continuous variables)**: remove observations with |z| > 4 (applied to age and outcome counts; note outcomes are bounded 0-30, but the rule is applied consistently).
- **Categorical variables**: exclude levels with <5% weighted membership.
- **Missingness**:
  - primary approach: complete-case on outcome, exposure, age, weights, and core covariates.
  - missing or non-substantive responses in outcomes/exposure are coded as missing and excluded.

## Planned hypotheses (aligned to literature)
- H1 (primary): Age modifies the nicotine--physically unhealthy days association; nicotine-associated differences are larger at older ages.
- H2 (secondary): Age modifies the nicotine--mentally unhealthy days association; nicotine-associated differences are larger at younger-to-middle ages and attenuate with age.
- H3 (secondary): Recent nicotine use is associated with more physically unhealthy days.
- H4 (secondary): Recent nicotine use is associated with more mentally unhealthy days.

## Outputs
- `04-analysis/outputs/figures/`: predicted curves, distribution plots, STROBE flow diagram.
- `04-analysis/outputs/tables/`: weighted descriptives and regression tables (LaTeX).
- `04-analysis/results_summary.md`: results narrative suitable for manuscript Results.
