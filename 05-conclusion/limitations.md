# Limitations

This study has several limitations that should shape interpretation.

## Design and causal interpretation

- **Cross-sectional NHANES design**: Exposure and outcomes were measured at the same time. Associations may reflect reverse causation (e.g., poorer health influencing nicotine use), shared causes, or bidirectional dynamics rather than effects of nicotine use.
- **Selection and survivorship**: Older age groups may represent a selected subset of nicotine users (e.g., healthier survivors or those who changed patterns over time). Such selection can distort age-by-exposure interactions.

## Measurement considerations

- **Healthy Days outcomes are bounded, self-reported counts**: Physically and mentally unhealthy days are reported on a 0--30 scale with 30-day recall, which is susceptible to recall error and heaping (e.g., rounding). Reliability is generally acceptable for surveillance, but may be lower among older adults, which could attenuate estimated associations and interactions [@Andresen2003RetestReliabilityHRQOL; @Moriarty2003HealthyDays].
- **Exposure definition captures heterogeneous nicotine sources**: "Any nicotine-containing product use (past 5 days)" includes combustible products, smokeless products, and nicotine replacement therapy. This heterogeneity reduces interpretability with respect to product-specific effects and may introduce confounding by indication (e.g., nicotine replacement therapy use during a quit attempt).
- **Time-window mismatch**: The exposure window (past 5 days) does not align perfectly with the outcome window (past 30 days). This may dilute associations if nicotine use varies over the month, and may amplify associations if recent use is correlated with acute symptoms or distress.

## Confounding and model specification

- **Residual confounding**: Although models adjusted for key sociodemographics (including poverty income ratio), unmeasured or incompletely measured factors could explain part of the associations (e.g., chronic disease burden, pain conditions, sleep problems, alcohol and other substance use, depression diagnoses, health care access, and life stressors). Prior work highlights strong links between smoking/nicotine exposure and depression-related constructs, underscoring the potential for confounding and bidirectionality [@Glassman1990SmokingCessationMajorDepression; @Taylor2014MentalHealthAfterCessation; @Guo2024NHANESTobaccoExposureDepressionMR].
- **Linear modeling of count outcomes**: The primary analyses used a survey-weighted linear model on a bounded count outcome. While the additive scale is easy to interpret (difference in unhealthy days), it may not fully capture skewness, floor effects, or heteroscedasticity common in Healthy Days outcomes.
- **Nonlinearity and subgroup heterogeneity**: Age was modeled linearly as an effect modifier. If age modification is nonlinear (e.g., stronger in midlife), a linear interaction can mask important patterns.

## NHANES-specific constraints and generalizability

- **Complex survey design and weights**: Estimates rely on NHANES interview weights pooled across cycles, and standard errors depend on correct handling of clustering and stratification. Weighted analyses improve national representativeness for the sampled civilian, non-institutionalized U.S. population, but do not address all sources of bias (e.g., measurement error, nonresponse related to both exposure and outcomes).
- **Exclusion due to missingness and small subgroups**: The analytic sample excludes participants with missing exposure/covariates and drops race/ethnicity levels with <5% weighted membership, which can limit generalizability and may disproportionately affect smaller populations.
