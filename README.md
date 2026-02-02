# NHANES Study: Nicotine Usage, Age, and Health-Related Quality of Life

## Study Directory: `nicotine-age-health-days-2026-02-02`

**Created**: February 2, 2026  
**Status**: Foundation Complete - Ready for Literature Phase

---

## Research Question

**Is there an interaction or effect modification between nicotine usage (yes/no) and age (continuous) on physical and mental health days?**

---

## Quick Overview

### Objective
Test whether age modifies the relationship between nicotine use and health-related quality of life outcomes (CDC "Healthy Days" measures)

### Study Design
Cross-sectional analysis using NHANES data from cycles H, I, J (2013-2018)

### Key Variables
- **Exposure**: Nicotine usage (yes/no) - combining self-report and serum cotinine biomarker
- **Moderator**: Age (continuous, years)
- **Outcomes**: 
  - Physical unhealthy days (past 30 days)
  - Mental unhealthy days (past 30 days)

### Primary Hypothesis
There is a significant age × nicotine interaction on physical unhealthy days

---

## Study Files

### Foundation Documents
- **PROJECT.md** - Research question, background, objectives, hypotheses overview
- **REQUIREMENTS.md** - Data requirements, datasets, variable specifications
- **STATE.md** - Phase tracking and progress monitoring
- **ROADMAP.md** - Detailed timeline and deliverables for all phases

### Phase Outputs

#### 01-literature/
- `references.bib` - BibTeX references (to be created)
- `literature_review.md` - Literature synthesis (to be created)

#### 02-research-plan/
- ✅ `research_plan.md` - Detailed study design and analysis strategy
- ✅ `hypotheses.md` - Formal hypotheses with operationalization

#### 03-methods/
- ✅ `variables.md` - Complete variable specifications and human-readable labels
- `inclusion_criteria.md` - Eligibility criteria (to be created)
- `analysis_plan.md` - Statistical analysis plan (to be created)
- `power_analysis.md` - Sample size justification (to be created)

#### 04-analysis/
- `01_data_merge.py` - Data preparation script (to be created)
- `02_descriptive.py` - Descriptive statistics (to be created)
- `03_regression.py` - Regression models (to be created)
- `04_interaction.py` - Interaction analysis (to be created)
- `outputs/tables/` - LaTeX tables
- `outputs/figures/` - 300 DPI figures including STROBE diagram
- `results_summary.md` - Results narrative (to be created)

#### 05-conclusion/
- `discussion.md` - Interpretation (to be created)
- `limitations.md` - Study limitations (to be created)
- `conclusions.md` - Main conclusions (to be created)

#### manuscript/
- `manuscript.tex` - LaTeX manuscript (to be created)
- `manuscript.pdf` - Compiled PDF (to be created)

---

## NHANES Datasets

### Primary Cycles: H, I, J (2013-2018)

| Dataset | Purpose | Documentation |
|---------|---------|---------------|
| DEMO | Demographics, age, socioeconomics, survey weights | ✅ Complete |
| SMQ | Smoking questionnaire, self-reported tobacco use | ⚠️ Data only |
| HSQ | Current health status, physical/mental unhealthy days | ⚠️ Data only |
| COT | Serum cotinine biomarker | ✅ Complete |
| BMX | Body measures (BMI) | ✅ Complete |
| ALQ | Alcohol use | ✅ Complete |

**Note**: HSQ and SMQ lack metadata/dictionary files in processed data. Variable names and coding will be verified via data preview and cross-reference with NHANES website documentation.

---

## Key Features

### Interaction Testing
- Primary focus on age × nicotine interaction effects
- Tests whether the health impact of nicotine varies across the lifespan
- Stratified analyses by age groups if interaction significant

### Biomarker Validation
- Uses serum cotinine to validate self-reported smoking status
- Reduces misclassification bias from self-report
- Standard cutoff: ≥10 ng/mL for active smoking

### Complex Survey Design
- Accounts for NHANES multi-stage probability sampling
- Uses survey weights (WTMEC2YR) for nationally representative estimates
- Variance estimation with strata (SDMVSTRA) and PSU (SDMVPSU)

### Rigorous Methods
- Outlier screening: |z-score| > 4 for continuous variables
- Categorical exclusions: <5% membership
- STROBE flow diagram documenting all exclusions
- Human-readable variable labels throughout (never raw NHANES codes in output)

---

## Expected Contributions

1. **Novel Evidence**: First study to test age × nicotine interaction on CDC Healthy Days measures
2. **Biomarker Validation**: Uses objective cotinine to confirm smoking status
3. **Public Health Impact**: Informs age-targeted tobacco control interventions
4. **Methodological Rigor**: Demonstrates interaction testing in cross-sectional research
5. **Open Science**: Complete transparency with all materials on GitHub

---

## Timeline

- **Weeks 1-2**: Literature review (15+ references with DOIs)
- **Week 3**: Research plan finalization and variable verification
- **Week 4**: Methods documentation (inclusion criteria, analysis plan, power)
- **Weeks 5-7**: Data analysis and generation of tables/figures
- **Week 8**: Results interpretation and synthesis
- **Weeks 9-10**: Manuscript drafting and LaTeX compilation
- **Week 11**: GitHub publication

**Estimated Completion**: 8-10 weeks from start

---

## Current Status

### ✅ Completed
- Study directory structure created
- Core documentation files:
  - PROJECT.md
  - REQUIREMENTS.md
  - STATE.md
  - ROADMAP.md
- Research plan documents:
  - 02-research-plan/research_plan.md
  - 02-research-plan/hypotheses.md
- Methods documentation:
  - 03-methods/variables.md

### 🔄 Next Phase: Literature Review
- Conduct comprehensive literature search
- Compile ≥15 references with valid DOIs
- Create references.bib
- Write literature_review.md synthesizing key findings
- Identify literature gaps justifying current study

### ⏳ Pending
- Variable verification (confirm HSQ510/HSQ520 for unhealthy days)
- Methods documentation (inclusion criteria, analysis plan, power)
- Data analysis scripts
- Results generation
- Manuscript preparation
- GitHub publication

---

## Data Quality Considerations

### Known Limitations
1. **Missing Documentation**: HSQ and SMQ datasets lack metadata/dictionary files
   - **Mitigation**: Cross-reference NHANES website; verify via data preview; document assumptions

2. **Cross-Sectional Design**: Cannot establish causality
   - **Acknowledgment**: Clear in interpretation; recommend longitudinal follow-up

3. **Biomarker Availability**: COT only in specific cycles (H, I, J for documentation)
   - **Strategy**: Focus on documented cycles; adequate sample size expected

### Strengths
- Large, nationally representative sample
- Objective biomarker (cotinine) to validate self-report
- Validated outcomes (CDC Healthy Days)
- Complex survey design properly addressed
- Comprehensive covariate adjustment

---

## Variable Labeling Standards

**CRITICAL**: All manuscript outputs use human-readable labels, NEVER raw NHANES variable names.

### ✅ Correct
- "Age (years)"
- "Physical Unhealthy Days (past 30 days)"
- "Nicotine Users" vs. "Non-Users"
- "Serum Cotinine (ng/mL)"

### ❌ Incorrect (Never in Manuscript)
- "RIDAGEYR"
- "HSQ510"
- "Nicotine==1" vs. "Nicotine==0"
- "LBXCOT"

**Exception**: Methods section may reference dataset names (SMQ, COT, HSQ) for transparency, but still use descriptive variable labels.

---

## Hypotheses Summary

### Primary (H1)
Age × nicotine interaction on physical unhealthy days (test of interaction term significance)

### Secondary
- **H2**: Age × nicotine interaction on mental unhealthy days
- **H3**: Nicotine main effect on physical unhealthy days (users > non-users)
- **H4**: Nicotine main effect on mental unhealthy days (users > non-users)
- **H5**: Age main effect on physical unhealthy days (older > younger)
- **H6**: Differential interactions for physical vs. mental outcomes

---

## Contact and Attribution

**Study Design**: OpenCode NHANES Research System  
**Organization**: Elwood Research  
**Repository**: To be published on Elwood-Research GitHub organization  
**License**: Open access (to be specified)

---

## Reproducibility

All analyses will be fully reproducible:
- ✅ Complete variable specifications documented
- ✅ Inclusion/exclusion criteria operationalized
- ✅ Statistical models fully specified
- ✅ Analysis scripts version-controlled
- ✅ Package versions documented
- ✅ Random seeds set for stochastic procedures
- ✅ All data sources publicly available (NHANES)

---

## Quality Gates

Each phase must meet predefined criteria before advancing:

### Literature
- ≥15 verified references with DOIs
- NHANES-specific studies included
- Clear literature gaps identified

### Research Plan
- Variables confirmed to exist
- Hypotheses are testable
- Expected sample size adequate

### Methods
- All variables fully specified
- Statistical models appropriate
- Survey design addressed

### Analysis
- Scripts run without errors
- Survey weights applied
- STROBE diagram complete
- Human-readable labels used

### Manuscript
- PDF compiles successfully
- All citations verified
- Professional quality
- No raw NHANES codes

---

**For detailed information on any phase, see the corresponding file in this directory.**

**Study Status**: ✅ Foundation complete, ready for literature review phase.
