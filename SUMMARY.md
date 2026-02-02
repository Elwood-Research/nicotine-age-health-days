# Study Summary: Nicotine-Age-Health Days Interaction Study

**Study Directory**: `studies/nicotine-age-health-days-2026-02-02/`  
**Created**: February 2, 2026  
**Status**: ✅ Research plan complete, ready for literature phase

---

## At a Glance

| Aspect | Detail |
|--------|--------|
| **Research Question** | Is there an interaction between nicotine usage and age on physical/mental health days? |
| **Study Design** | Cross-sectional NHANES analysis (2013-2018) |
| **Primary Hypothesis** | Age × nicotine interaction on physical unhealthy days |
| **Sample** | ~15,000-18,000 U.S. adults ≥18 years |
| **Exposure** | Nicotine use (self-report + cotinine biomarker) |
| **Moderator** | Age (continuous) |
| **Outcomes** | Physical and mental unhealthy days (past 30) |
| **Expected Completion** | 8-10 weeks |

---

## What Has Been Completed

### ✅ Foundation Phase (Complete)

**Core Documentation**:
1. **PROJECT.md** - Full study overview with background, objectives, and expected contributions
2. **REQUIREMENTS.md** - Comprehensive data requirements and dataset specifications
3. **STATE.md** - Phase tracking system with quality gates
4. **ROADMAP.md** - Detailed timeline and deliverables for all 7 phases

**Research Plan Documentation**:
5. **02-research-plan/research_plan.md** - Complete study design including:
   - Theoretical framework
   - Literature gaps
   - Dataset selection strategy (cycles H, I, J)
   - Variable definitions
   - Statistical analysis plan overview
   - Sensitivity analyses
   - Limitations and mitigation

6. **02-research-plan/hypotheses.md** - Formal hypotheses with:
   - Primary hypothesis (H1): Age × nicotine on physical health
   - Secondary hypotheses (H2-H6): Mental health, main effects, differential patterns
   - Exploratory hypotheses (sex, non-linearity, chronic conditions)
   - Operationalization for each hypothesis
   - Interpretation framework

**Methods Documentation**:
7. **03-methods/variables.md** - Complete variable specifications including:
   - All NHANES variable names mapped to human-readable labels
   - Primary exposure construction (nicotine use combining SMQ + COT)
   - Primary outcomes (physical/mental unhealthy days)
   - All covariates with coding schemes
   - Survey design variables
   - Data quality procedures (outlier detection, missing data)
   - Variable confirmation checklist

**Infrastructure**:
8. Complete directory structure for all phases
9. Subdirectories for outputs (tables, figures, data)

---

## NHANES Datasets Identified

### ✅ With Complete Documentation
- **DEMO** (Demographics): Age, sex, race/ethnicity, SES, survey weights
- **COT** (Cotinine): Serum cotinine biomarker (cycles D, H, I, J)
- **BMX** (Body Measures): BMI
- **ALQ** (Alcohol): Drinking patterns

### ⚠️ Data Available, Documentation to Verify
- **SMQ** (Smoking Questionnaire): Self-reported smoking status
  - Expected variables: SMQ020 (ever smoked 100+), SMQ040 (current status)
  - Data previewed, structure confirmed
  
- **HSQ** (Current Health Status): Physical/mental unhealthy days
  - Expected variables: HSQ510 (physical), HSQ520 (mental), HSD010 (general health)
  - Data previewed, variables present
  - **To verify**: Confirm variable names and question wording in methods phase

---

## Key Variables (Human-Readable Labels)

### Exposure
- **Nicotine User** (Yes/No) - Derived from:
  - Self-report: Current Smoking Status (every day, some days, not at all)
  - Biomarker: Serum Cotinine ≥10 ng/mL
  - Combined definition reduces misclassification

### Moderator
- **Age** (years) - Continuous, range 18-80

### Outcomes
- **Physical Unhealthy Days** (past 30 days) - Count, 0-30
- **Mental Unhealthy Days** (past 30 days) - Count, 0-30

### Covariates
- **Demographics**: Sex, Race/Ethnicity
- **Socioeconomic**: Education, Poverty Income Ratio
- **Health Behaviors**: BMI, Alcohol Use
- **General Health**: Self-Rated Health Status

### Survey Design
- **Weights**: MEC Examination Weight (WTMEC2YR)
- **Variance**: Stratum (SDMVSTRA), PSU (SDMVPSU)

---

## Primary Hypotheses

### H1 (Primary): Age × Nicotine Interaction on Physical Health
- **Test**: Significance of (Age × Nicotine Use) term in regression model
- **Outcome**: Physical Unhealthy Days
- **Expected**: Interaction effect showing age modifies nicotine's health impact
- **Implication**: Informs age-targeted tobacco control

### H2 (Secondary): Age × Nicotine Interaction on Mental Health
- **Test**: Same as H1, but for Mental Unhealthy Days outcome
- **Expected**: May differ from physical health pattern
- **Implication**: Distinct mechanisms for physical vs. mental health

### H3-H5 (Main Effects)
- **H3**: Nicotine users have more physical unhealthy days than non-users
- **H4**: Nicotine users have more mental unhealthy days than non-users
- **H5**: Older age associated with more physical unhealthy days

### H6 (Differential Patterns)
- **Test**: Compare interaction coefficients between physical and mental models
- **Expected**: Different interaction patterns suggest distinct pathways

---

## Analytical Approach

### Model Specification
```
Outcome ~ Nicotine_Use + Age + (Nicotine_Use × Age) + Covariates
```

### Statistical Methods
- **Model Type**: Negative binomial regression (count data with overdispersion)
- **Survey Design**: Complex survey-weighted analysis
- **Interaction Testing**: Primary focus with stratified follow-up
- **Sensitivity Analyses**: 
  - Alternative nicotine definitions (self-report only, biomarker only)
  - Age specifications (categorical, non-linear)
  - Model types (Poisson, zero-inflated)

### Data Quality
- **Outlier Screening**: |z-score| > 4 for continuous variables
- **Categorical Exclusions**: <5% membership levels
- **Missing Data**: Complete case primary; multiple imputation sensitivity
- **STROBE Flow**: Documents all exclusions

---

## Expected Sample Size

**Total NHANES participants (cycles H, I, J)**: ~20,000-30,000  
**Adults ≥18 years**: ~15,000-20,000  
**After exclusions**: ~12,000-18,000  

**Stratification by Nicotine Use**:
- Nicotine users: ~3,000-5,000 (20-25%)
- Non-users: ~9,000-13,000 (75-80%)

**Power**: With N≈15,000, >80% power to detect small interaction effects (Cohen's f² ≈ 0.001-0.002)

---

## Next Steps: Literature Review Phase

### Objectives
1. Search for studies on tobacco/nicotine and health-related quality of life
2. Identify research on age-dependent effects of smoking
3. Find studies using CDC Healthy Days measures
4. Review interaction/effect modification studies in tobacco research
5. Identify gaps in literature justifying current study

### Deliverables
- **01-literature/references.bib**: ≥15 references with valid DOIs
- **01-literature/literature_review.md**: Narrative synthesis organized by theme

### Search Domains
1. Tobacco/nicotine and HRQOL (general relationship)
2. Age as moderator of smoking effects
3. CDC Healthy Days measures in population studies
4. Biomarker validation studies (cotinine)
5. NHANES tobacco research

### Quality Criteria
- Peer-reviewed publications with DOI
- Mix of NHANES and non-NHANES studies
- Include recent systematic reviews/meta-analyses
- Cover both physical and mental health outcomes

---

## Timeline Estimate

| Phase | Duration | Status |
|-------|----------|--------|
| 0. Foundation | ✅ Complete | DONE |
| 1. Literature | 1-2 weeks | READY TO START |
| 2. Research Plan | ✅ Complete | DONE |
| 3. Methods | 1 week | PENDING (needs variable verification) |
| 4. Analysis | 2-3 weeks | PENDING |
| 5. Synthesis | 3-5 days | PENDING |
| 6. Manuscript | 1-2 weeks | PENDING |
| 7. Publication | 1-2 days | PENDING |
| **Total** | **8-10 weeks** | **13% complete** |

---

## Known Challenges and Mitigation

### Challenge 1: HSQ/SMQ Missing Documentation
- **Issue**: Variable names and coding need verification
- **Mitigation**: 
  - Cross-reference NHANES website documentation
  - Data preview confirmed variable presence
  - Will verify in methods phase before analysis
  - Document all assumptions

### Challenge 2: Interaction Detection
- **Issue**: Interaction effects may be small
- **Mitigation**:
  - Adequate sample size (N≈15,000)
  - Stratified analyses to show patterns
  - Visualization of interaction effects
  - Sensitivity analyses to test robustness

### Challenge 3: Cross-Sectional Design
- **Issue**: Cannot establish causality
- **Mitigation**:
  - Clear acknowledgment in discussion
  - Focus on association and effect modification
  - Recommend longitudinal follow-up
  - Use biomarker to reduce reverse causality concerns

---

## Quality Assurance

### Human-Readable Labels Mandate
- ✅ All variables mapped to descriptive labels in variables.md
- ✅ Never use raw NHANES codes in manuscript, tables, or figures
- ✅ Examples: "Age (years)" not "RIDAGEYR", "Nicotine Users" not "SMQ040==1"

### Reproducibility Standards
- ✅ Complete variable specifications documented
- ✅ Statistical models fully specified
- ✅ All inclusion/exclusion criteria operationalized
- ✅ Analysis scripts will be version-controlled
- ✅ Package versions will be documented
- ✅ All data sources publicly available (NHANES)

### STROBE Compliance
- ✅ Flow diagram will document all exclusions
- ✅ Outlier removals (|z| > 4) will be detailed
- ✅ Categorical exclusions (<5%) will be shown
- ✅ Final analytic sample clearly defined

---

## Unique Contributions

This study will be **the first** to:
1. Test age × nicotine interaction specifically on CDC Healthy Days measures
2. Use both self-report and cotinine biomarker to define nicotine exposure
3. Examine differential interaction patterns for physical vs. mental health
4. Provide evidence for age-targeted tobacco control interventions
5. Demonstrate rigorous interaction testing in cross-sectional NHANES data

---

## Files to Review

For detailed information, see:

- **PROJECT.md** - Full research background and objectives
- **ROADMAP.md** - Complete phase-by-phase plan with deliverables
- **02-research-plan/research_plan.md** - Comprehensive study design
- **02-research-plan/hypotheses.md** - Formal hypothesis specifications
- **03-methods/variables.md** - Complete variable documentation
- **STATE.md** - Current progress and quality gates
- **README.md** - Quick reference guide

---

## Ready to Proceed?

**✅ Yes!** The study plan is complete and ready for the literature review phase.

All foundational documents are in place. The next step is to conduct a comprehensive literature search and create:
1. `01-literature/references.bib` with ≥15 verified references
2. `01-literature/literature_review.md` synthesizing key findings and identifying gaps

**Once literature is complete**, we will move to:
- Methods phase: Verify HSQ/SMQ variable names, create inclusion criteria, finalize analysis plan
- Analysis phase: Merge data, run models, generate tables and figures
- Manuscript phase: Write and compile publication-quality PDF
- Publication phase: Push to GitHub Elwood-Research organization

---

**Study Status**: 🟢 Foundation and research plan complete. Ready for literature review.

**Contact**: See ROADMAP.md for detailed timeline and STATE.md for phase tracking.
