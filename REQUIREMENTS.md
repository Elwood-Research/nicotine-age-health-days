# Data Requirements: Nicotine-Age-Health Days Study

## NHANES Datasets Required

### 1. Demographics (DEMO)
- **Purpose**: Age, sex, race/ethnicity, socioeconomic variables
- **Status**: ✅ Both data and documentation available
- **Cycles**: B, C, D, E, F, G, H, I, J, L (2001-2002 through 2021-2022)
- **Key Variables**:
  - `SEQN`: Respondent sequence number (unique identifier)
  - `RIDAGEYR`: Age in years at screening
  - `RIAGENDR`: Gender
  - `RIDRETH1` / `RIDRETH3`: Race/Hispanic origin
  - `DMDEDUC2` / `DMDEDUC3`: Education level
  - `INDFMPIR`: Family poverty income ratio
  - `WTMEC2YR`: Full sample 2-year MEC exam weight
  - `SDMVPSU`: Masked variance pseudo-PSU
  - `SDMVSTRA`: Masked variance pseudo-stratum

### 2. Smoking Questionnaire (SMQ)
- **Purpose**: Self-reported smoking and tobacco use behavior
- **Status**: ✅ Both data and documentation available
- **Cycles**: Multiple cycles available (B, C, D, E, F, G, H, I, J, L)
- **Key Variables** (based on preview):
  - `SEQN`: Respondent sequence number
  - `SMQ020`: Ever smoked at least 100 cigarettes
  - `SMQ040`: Current smoking status (every day, some days, not at all)
  - `SMD030`: Age started smoking cigarettes regularly
  - Additional variables on smoking frequency, cessation attempts

### 3. Current Health Status (HSQ)
- **Purpose**: Physical and mental unhealthy days (CDC Healthy Days measures)
- **Status**: ✅ Both data and documentation available
- **Cycles**: Multiple cycles available (B, C, D, E, F, G, H, I, J, L)
- **Key Variables**:
  - `SEQN`: Respondent sequence number
  - `HSD010`: General health condition
  - `HSQ470`: Number of days physical health was not good (past 30 days)
  - `HSQ480`: Number of days mental health was not good (past 30 days)
  - Additional health status indicators

### 4. Recent Tobacco/Nicotine Use (SMQRTU)
- **Purpose**: Primary nicotine use exposure (any nicotine-containing product use)
- **Status**: ✅ Both data and documentation available
- **Cycles**: D, E, F, G (2005-2012)
- **Key Variables**:
  - `SEQN`: Respondent sequence number
  - `SMQ680`: Used any product containing nicotine in the past 5 days? (yes/no)
  - Optional: product-type indicators (e.g., cigarettes, pipes, cigars, chewing tobacco/snuff) for sensitivity analyses

### 5. Body Measures (BMX)
- **Purpose**: BMI as health status covariate
- **Status**: ✅ Both data and documentation available
- **Cycles**: B, C, D, E, F, G, H, I, J, L
- **Key Variables**:
  - `SEQN`: Respondent sequence number
  - `BMXBMI`: Body Mass Index (kg/m²)
  - `BMXWT`: Weight (kg)
  - `BMXHT`: Standing height (cm)

### 6. Alcohol Use (ALQ)
- **Purpose**: Alcohol consumption as covariate
- **Status**: ✅ Both data and documentation available
- **Cycles**: B, C, D, E, F, G, H, I, J, L
- **Key Variables**:
  - `SEQN`: Respondent sequence number
  - `ALQ130`: Average number of alcoholic drinks per day (past 12 months)
  - Additional variables on drinking frequency and patterns

### 7. Medical Conditions Questionnaire (MCQ)
- **Purpose**: Chronic disease burden as covariate
- **Status**: To be verified
- **Expected Variables**:
  - Diabetes diagnosis
  - Cardiovascular disease
  - Asthma/COPD
  - Cancer
  - Hypertension

## Dataset Selection Strategy

### Preferred Cycles
- **Primary**: Cycles D, E, F, G (2005-2012)
  - Rationale: overlap of (a) CDC Healthy Days outcomes and (b) a single nicotine-use-any indicator with consistent wording and local documentation.

### Inclusion Criteria
- Adults aged ≥18 years
- Complete data on:
  - Physical and/or mental unhealthy days
  - Smoking status (self-report and/or cotinine)
  - Age
  - Key covariates
- Completed MEC examination (for biomarker data)

### Exclusion Criteria
- Missing outcome data (physical/mental unhealthy days)
- Missing exposure data (nicotine use)
- Extreme outliers on continuous variables (|z| > 4)

## Variable Definitions

### Nicotine Usage (Primary Exposure)
Primary definition:

- **Any nicotine use (past 5 days)**: `SMQ680` coded to a binary yes/no exposure.

Sensitivity definitions (if feasible):

- **Current cigarette smoking**: derived from standard smoking questionnaire items.
- **Product-specific nicotine use**: separate indicators (e.g., cigarettes vs smokeless tobacco) where available.

### Age (Primary Moderator)
- **Variable**: RIDAGEYR from DEMO
- **Type**: Continuous (years)
- **Centering**: May center at mean age for interaction interpretation

### Physical Unhealthy Days (Primary Outcome)
- **Variable**: `HSQ470`
- **Type**: Count (0-30 days)
- **Question**: "Now thinking about your physical health, which includes physical illness and injury, for how many days during the past 30 days was your physical health not good?"

### Mental Unhealthy Days (Secondary Outcome)
- **Variable**: `HSQ480`
- **Type**: Count (0-30 days)
- **Question**: "Now thinking about your mental health, which includes stress, depression, and problems with emotions, for how many days during the past 30 days was your mental health not good?"

## Data Quality Considerations

### Known Limitations
1. **Distributional shape**: Unhealthy-days outcomes are bounded (0-30) and often skewed
    - Plan: Screen for zero-inflation and ceiling at 30 days
    - Consider appropriate count data models (negative binomial, zero-inflated)

### Verification Steps
1. Preview all datasets for each selected cycle
2. Check variable names and distributions
3. Verify merge keys (SEQN) across datasets
4. Assess missing data patterns
5. Document any inconsistencies across cycles

## Survey Design Variables

Required for all analyses to account for complex survey design:
- **Primary weight**: WTINT2YR (interview weight) for questionnaire-only analytic sample
- **Sensitivity weight**: WTMEC2YR (exam weight) if restricting to MEC-measured covariates (e.g., BMI)
- **Stratum**: SDMVSTRA (masked variance pseudo-stratum)
- **PSU**: SDMVPSU (masked variance pseudo-PSU)

## Next Steps

1. ✅ Confirm HSQ variable names for physical/mental unhealthy days
2. ✅ Verify SMQ variable structure for smoking status
3. ✅ Determine optimal cycles based on data completeness
4. ✅ Calculate expected sample size for power analysis
5. ✅ Document variable coding schemes
6. ✅ Create preliminary merge strategy

## Human-Readable Variable Labels

The following labels will be used in all tables, figures, and manuscript text (never use raw NHANES variable names):

| NHANES Variable | Human-Readable Label |
|----------------|---------------------|
| SEQN | Participant ID |
| RIDAGEYR | Age (years) |
| RIAGENDR | Sex |
| RIDRETH1/RIDRETH3 | Race/Ethnicity |
| SMQ020 | Ever Smoked 100+ Cigarettes |
| SMQ040 | Current Smoking Status |
| SMQ680 | Any Nicotine Use (past 5 days) |
| HSQ470 | Physical Unhealthy Days (past 30 days) |
| HSQ480 | Mental Unhealthy Days (past 30 days) |
| HSD010 | Self-Rated General Health |
| BMXBMI | Body Mass Index (kg/m²) |
| ALQ130 | Average Alcoholic Drinks per Day |
| DMDEDUC2 | Education Level |
| INDFMPIR | Poverty Income Ratio |
| WTINT2YR | Interview Sample Weight |
| WTMEC2YR | Examination Sample Weight (sensitivity only) |
| SDMVSTRA | Survey Stratum |
| SDMVPSU | Survey PSU |
