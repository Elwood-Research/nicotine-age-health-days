# NHANES Study: Nicotine Use, Age, and Health-Related Quality of Life

## Research Question

Is there an interaction or effect modification between nicotine usage (yes/no) and age (continuous) on physical and mental health days?

## Background

Health-related quality of life (HRQOL) is a critical public health outcome that encompasses physical and mental well-being. The CDC's "Healthy Days" measures provide simple, validated metrics for assessing the number of days in the past 30 days that physical or mental health was not good. 

Nicotine use, particularly through cigarette smoking, is a well-established risk factor for numerous chronic conditions and may directly impact both physical and mental health. Age is another fundamental determinant of health status, with health-related quality of life typically declining with advancing age due to accumulation of chronic conditions, functional limitations, and age-related physiological changes.

However, the relationship between nicotine use and health outcomes may vary across the lifespan. The interaction between nicotine use and age on HRQOL remains understudied. Understanding whether age modifies the association between nicotine use and unhealthy days could inform age-specific tobacco control interventions and public health messaging.

## Objectives

1. **Primary Objective**: To test whether age modifies the association between nicotine usage and physical unhealthy days (interaction effect)

2. **Secondary Objectives**:
   - To test whether age modifies the association between nicotine usage and mental unhealthy days
   - To quantify the main effects of nicotine usage and age on physical and mental unhealthy days
   - To assess whether the interaction patterns differ between physical and mental health outcomes

## Hypotheses

### Primary Hypothesis
- **H1**: There is a significant interaction between nicotine usage and age on physical unhealthy days, such that the association between nicotine use and physical unhealthy days differs across age groups

### Secondary Hypotheses
- **H2**: There is a significant interaction between nicotine usage and age on mental unhealthy days
- **H3**: Nicotine users report more physical unhealthy days than non-users (main effect)
- **H4**: Nicotine users report more mental unhealthy days than non-users (main effect)
- **H5**: Older age is associated with more physical unhealthy days (main effect)
- **H6**: The interaction effect differs between physical and mental health outcomes

## Expected Contributions

This study will:
- Provide novel evidence on age-dependent effects of nicotine use on health-related quality of life
- Inform targeted tobacco cessation interventions for specific age groups
- Contribute to understanding differential vulnerability to nicotine's health impacts across the lifespan
- Demonstrate the importance of testing interaction effects in observational health research
- Generate evidence to support age-tailored public health messaging about tobacco use

## Study Design

- **Data Source**: NHANES (National Health and Nutrition Examination Survey)
- **Study Design**: Cross-sectional analysis
- **Target Population**: U.S. civilian non-institutionalized adults aged 18 years and older
- **Sample**: Nationally representative sample from eligible NHANES cycles

## Key Variables

### Primary Exposure
- **Nicotine Usage**: Binary indicator (yes/no) based on recent use of any nicotine-containing product (questionnaire)

### Primary Moderator
- **Age**: Continuous variable (years)

### Primary Outcomes
- **Physical Unhealthy Days**: Number of days in past 30 days physical health was not good
- **Mental Unhealthy Days**: Number of days in past 30 days mental health was not good

### Covariates
- Demographic: Sex, race/ethnicity, education, income
- Health behaviors: Alcohol use, physical activity
- Health status: BMI, chronic conditions
- Socioeconomic: Employment status, marital status

## Analysis Plan Overview

1. **Descriptive Analysis**: Characterize the sample by nicotine use status
2. **Bivariate Analysis**: Examine associations between nicotine use, age, and health outcomes
3. **Multivariable Regression**: 
   - Model physical unhealthy days with nicotine use, age, nicotine×age interaction
   - Model mental unhealthy days with nicotine use, age, nicotine×age interaction
   - Adjust for key confounders
4. **Interaction Testing**: Formal test of interaction terms and stratified analyses
5. **Sensitivity Analysis**: Test robustness using different nicotine use definitions

## Data Source Notes

- This study uses only locally available processed NHANES data and documentation in `Processed Data/Data/` and `Processed Data/Doc/`.
- The primary analytic window is NHANES 2005-2012 to align outcomes and exposure definitions with complete local documentation.

## Timeline

- **Phase 1** (Literature): Review existing evidence on nicotine, age, and HRQOL
- **Phase 2** (Research Plan): Finalize hypotheses and analysis approach
- **Phase 3** (Methods): Specify variables, inclusion criteria, and statistical models
- **Phase 4** (Analysis): Merge datasets, conduct analyses, generate tables/figures
- **Phase 5** (Synthesis): Interpret findings and discuss implications
- **Phase 6** (Manuscript): Prepare publication-quality manuscript with LaTeX

## Expected Deliverables

- Literature review synthesis
- Detailed research plan and hypotheses
- Methods documentation with variable specifications
- Reproducible analysis scripts (Python)
- Results summary with tables and figures
- STROBE flow diagram
- Publication-ready manuscript (PDF)
- GitHub repository with complete study materials
