# Study Roadmap: Nicotine-Age-Health Days Study

**Study**: Interaction Between Nicotine Usage and Age on Physical and Mental Health Days

**Directory**: `studies/nicotine-age-health-days-2026-02-02/`

**Timeline**: Estimated 6-8 weeks for complete study

---

## Phase Overview

| Phase | Duration | Status | Key Deliverables |
|-------|----------|--------|------------------|
| 0. Foundation | ✅ Complete | DONE | PROJECT.md, REQUIREMENTS.md, STATE.md, ROADMAP.md |
| 1. Literature | 1-2 weeks | READY | references.bib, literature_review.md |
| 2. Research Plan | 3-5 days | PENDING | research_plan.md, hypotheses.md |
| 3. Methods | 1 week | PENDING | variables.md, analysis_plan.md |
| 4. Analysis | 2-3 weeks | PENDING | Scripts, tables, figures, STROBE |
| 5. Synthesis | 3-5 days | PENDING | discussion.md, conclusions.md |
| 6. Manuscript | 1-2 weeks | PENDING | manuscript.tex, manuscript.pdf |
| 7. Publication | 1-2 days | PENDING | GitHub repository |

---

## Detailed Phase Plans

### Phase 0: Foundation ✅ COMPLETE

**Objective**: Establish study infrastructure and core documentation

**Deliverables**:
- ✅ Study directory created: `studies/nicotine-age-health-days-2026-02-02/`
- ✅ Subdirectories for all phases
- ✅ `PROJECT.md`: Research question, background, objectives, hypotheses
- ✅ `REQUIREMENTS.md`: Data requirements, datasets, variable specifications
- ✅ `STATE.md`: Phase tracking and progress monitoring
- ✅ `ROADMAP.md`: This document

**Key Decisions**:
- Study focus: Age × nicotine interaction on physical/mental unhealthy days
- Primary data sources: DEMO, SMQ, HSQ, COT (cycles H, I, J preferred)
- Outcome measures: CDC Healthy Days (physical and mental unhealthy days)
- Exposure: Nicotine use (self-report + biomarker)
- Moderator: Age (continuous)

---

### Phase 1: Literature Review (NEXT PHASE)

**Duration**: 1-2 weeks

**Objective**: Synthesize existing evidence on nicotine/tobacco use, age, and health-related quality of life

**Search Strategy**:
1. **Tobacco and HRQOL**: General relationship between smoking/nicotine and health-related quality of life
2. **Age-dependent effects**: Studies examining how smoking impacts vary by age
3. **CDC Healthy Days**: Studies using physical/mental unhealthy days as outcomes
4. **Effect modification**: Interaction studies in tobacco research
5. **NHANES studies**: Prior NHANES research on smoking and health outcomes
6. **Biomarkers**: Studies using cotinine as nicotine exposure measure

**Search Terms**:
- "smoking" OR "tobacco" OR "nicotine" AND "quality of life" OR "HRQOL"
- "healthy days" OR "unhealthy days" AND "NHANES"
- "age" AND "smoking" AND "interaction" OR "effect modification"
- "cotinine" AND "health outcomes"
- "smoking" AND "physical health" OR "mental health"

**Inclusion Criteria for References**:
- Peer-reviewed publications with valid DOI
- Published in last 20 years (preference for recent)
- Relevant to nicotine/tobacco, age, and/or HRQOL
- Studies using NHANES data (prioritize but not exclusive)
- English language

**Target**: Minimum 15 verified references with DOIs

**Deliverables**:
- `01-literature/references.bib`: BibTeX file with all references, DOI fields required
- `01-literature/literature_review.md`: Narrative synthesis organized by theme:
  1. Tobacco use and health-related quality of life
  2. Age-related differences in smoking impacts
  3. CDC Healthy Days as HRQOL measures
  4. Effect modification in tobacco research
  5. Gaps and study rationale

**Success Criteria**:
- ≥15 references with valid DOIs
- Mix of NHANES and non-NHANES studies
- Coverage of key topic areas
- Clear identification of literature gaps justifying current study

---

### Phase 2: Research Plan

**Duration**: 3-5 days

**Objective**: Finalize study design, confirm variables exist, and specify testable hypotheses

**Tasks**:
1. **Variable Verification**:
   - Confirm HSQ variable names for physical/mental unhealthy days
   - Verify SMQ smoking status variables
   - Preview data from cycles H, I, J
   - Cross-reference with NHANES website for missing documentation
   
2. **Cycle Selection**:
   - Determine which cycles to include based on data completeness
   - Calculate expected sample size
   - Justify cycle selection
   
3. **Hypothesis Refinement**:
   - Formalize primary and secondary hypotheses
   - Specify interaction hypotheses precisely
   - Define main effect hypotheses
   
4. **Analysis Strategy**:
   - Outline regression approach for interaction testing
   - Specify covariates based on literature review
   - Plan sensitivity analyses

**Deliverables**:
- `02-research-plan/research_plan.md`:
  - Finalized study design
  - Confirmed datasets and cycles
  - Sample size estimates
  - Inclusion/exclusion criteria overview
  - Analysis strategy outline
  
- `02-research-plan/hypotheses.md`:
  - Primary hypothesis (age × nicotine on physical unhealthy days)
  - Secondary hypotheses (mental unhealthy days, main effects)
  - Directional predictions based on literature
  - Statistical tests to be used

**Success Criteria**:
- All key variables confirmed to exist in selected cycles
- Hypotheses are testable and clearly specified
- Expected sample size is adequate for interaction testing
- Analysis approach is appropriate for research questions

---

### Phase 3: Methods

**Duration**: 1 week

**Objective**: Create detailed, reproducible methods documentation

**Tasks**:
1. **Variable Specifications**:
   - Complete mapping of all NHANES variables to human-readable labels
   - Document coding schemes (e.g., nicotine user yes/no definition)
   - Specify cutoffs for biomarker (cotinine ≥10 ng/mL for smokers)
   
2. **Inclusion/Exclusion Criteria**:
   - Age ≥18 years
   - Complete outcome data
   - Complete exposure data
   - Survey examination participants (for weights)
   - Document exclusions for STROBE diagram
   
3. **Statistical Analysis Plan**:
   - Model specification with interaction terms
   - Covariate selection with justification
   - Count data model choice (negative binomial, zero-inflated)
   - Survey design methods (weights, strata, PSU)
   - Outlier handling (|z| > 4 rule)
   - Categorical exclusions (<5% membership)
   
4. **Power Analysis**:
   - Calculate detectable effect size for interaction
   - Assess adequacy of sample size
   - Plan for combined cycles if needed

**Deliverables**:
- `03-methods/variables.md`:
  - Complete variable table with NHANES names and human labels
  - Coding schemes for all variables
  - Data sources (datasets and cycles)
  
- `03-methods/inclusion_criteria.md`:
  - Detailed eligibility criteria
  - Exclusion criteria with rationale
  - Expected exclusion counts
  
- `03-methods/analysis_plan.md`:
  - Statistical models with formulas
  - Interaction testing approach
  - Sensitivity analyses
  - Software and packages to be used
  
- `03-methods/power_analysis.md`:
  - Sample size calculation
  - Detectable effect sizes
  - Justification for adequacy

**Success Criteria**:
- All variables fully specified and mapped
- Inclusion/exclusion criteria operationalized
- Statistical models appropriate for data and hypotheses
- Survey design properly addressed
- Power adequate for primary hypothesis

---

### Phase 4: Analysis

**Duration**: 2-3 weeks

**Objective**: Execute analysis plan, generate results, create tables and figures

**Tasks**:
1. **Data Preparation** (Week 1):
   - Merge datasets across selected cycles
   - Apply inclusion/exclusion criteria
   - Create derived variables (nicotine user, interaction terms)
   - Screen for outliers (|z| > 4)
   - Document STROBE flow
   
2. **Descriptive Analysis** (Week 1):
   - Table 1: Sample characteristics by nicotine use status
   - Distribution of physical/mental unhealthy days
   - Correlation between age and outcomes
   
3. **Primary Analysis** (Week 2):
   - Regression models with age × nicotine interaction
   - Physical unhealthy days outcome
   - Mental unhealthy days outcome
   - Test interaction significance
   
4. **Sensitivity Analyses** (Week 2):
   - Alternative nicotine definitions (self-report only, biomarker only)
   - Stratified analyses by age groups
   - Alternative model specifications
   
5. **Visualization** (Week 3):
   - STROBE flow diagram
   - Interaction plots (age × nicotine)
   - Distribution plots for outcomes
   - Forest plots for effect estimates

**Deliverables**:
- `04-analysis/01_data_merge.py`: Data import and merging
- `04-analysis/02_descriptive.py`: Descriptive statistics
- `04-analysis/03_regression.py`: Main regression models
- `04-analysis/04_interaction.py`: Interaction analysis and plots
- `04-analysis/outputs/tables/`:
  - `table1_descriptive.tex`: Sample characteristics
  - `table2_regression_physical.tex`: Physical unhealthy days models
  - `table3_regression_mental.tex`: Mental unhealthy days models
  - `table4_interaction.tex`: Interaction test results
- `04-analysis/outputs/figures/`:
  - `strobe_flow.png`: STROBE diagram (300 DPI)
  - `interaction_physical.png`: Age × nicotine on physical health
  - `interaction_mental.png`: Age × nicotine on mental health
  - `distribution_outcomes.png`: Outcome distributions
- `04-analysis/results_summary.md`: Narrative results summary

**Success Criteria**:
- All scripts run without errors
- Results are reproducible
- Survey weights applied correctly
- STROBE diagram shows all exclusions
- Tables in publication-quality LaTeX format
- Figures at 300 DPI with clear labels (human-readable, not NHANES codes)
- Primary interaction hypothesis addressed

---

### Phase 5: Synthesis

**Duration**: 3-5 days

**Objective**: Interpret findings and contextualize within existing literature

**Tasks**:
1. **Results Interpretation**:
   - Summarize key findings for each hypothesis
   - Interpret interaction effects with clinical/public health relevance
   - Compare findings to literature review
   
2. **Limitations**:
   - Cross-sectional design (no causality)
   - Self-report bias
   - Missing documentation for some datasets
   - Residual confounding
   - Generalizability
   
3. **Implications**:
   - Public health implications
   - Recommendations for tobacco control
   - Age-specific intervention considerations
   
4. **Future Directions**:
   - Longitudinal studies needed
   - Mechanisms of age-dependent effects
   - Intervention trials

**Deliverables**:
- `05-conclusion/discussion.md`:
  - Interpretation of main findings
  - Comparison to prior literature
  - Biological/behavioral mechanisms
  - Public health implications
  
- `05-conclusion/limitations.md`:
  - Study design limitations
  - Measurement limitations
  - Generalizability concerns
  
- `05-conclusion/conclusions.md`:
  - Main conclusions for each hypothesis
  - Overall study contribution
  - Clinical and policy recommendations
  - Future research directions

**Success Criteria**:
- Findings interpreted accurately relative to study design
- Limitations honestly acknowledged
- Implications are evidence-based
- Conclusions align with results (no overstatement)

---

### Phase 6: Manuscript

**Duration**: 1-2 weeks

**Objective**: Produce publication-quality manuscript in LaTeX

**Tasks**:
1. **Manuscript Drafting** (Week 1):
   - Abstract (structured, 250 words)
   - Introduction (background, literature gaps, study objectives)
   - Methods (data source, variables, analysis plan)
   - Results (descriptive, regression, interaction tests)
   - Discussion (interpretation, limitations, conclusions)
   - References (integrated from references.bib)
   
2. **Tables and Figures** (Week 1):
   - Integrate all LaTeX tables from analysis
   - Include all figures with captions
   - STROBE flow diagram in main text
   - Ensure human-readable labels throughout
   
3. **Formatting** (Week 2):
   - APA style formatting
   - natbib citations with numbered style
   - Proper sectioning and subsections
   - Figure and table placement
   
4. **Compilation** (Week 2):
   - Resolve LaTeX errors
   - Install missing TeX packages
   - Generate final PDF
   - Verify all references, figures, tables

**Deliverables**:
- `manuscript/manuscript.tex`: Main LaTeX document
- `manuscript/manuscript.pdf`: Compiled PDF
- `manuscript/tex_packages.txt`: Required TeX packages

**Formatting Standards**:
- APA formatting throughout
- natbib with numbered citations
- Human-readable variable labels (never NHANES codes)
- STROBE diagram included
- All tables and figures referenced in text
- References have DOI fields

**Success Criteria**:
- PDF compiles without errors
- Professional academic quality
- Suitable for peer-reviewed journal submission
- All citations verified with DOIs
- No raw NHANES variable names in manuscript text

---

### Phase 7: GitHub Publication

**Duration**: 1-2 days

**Objective**: Publish complete study to GitHub (Elwood-Research organization)

**Tasks**:
1. **Repository Preparation**:
   - Initialize git in study directory
   - Create .gitignore (exclude LaTeX aux files, but NOT final PDF)
   - Add README.md with study overview
   
2. **Git Workflow**:
   - Stage all study files
   - Commit with descriptive message
   - Set git author via environment variables
   
3. **GitHub Upload**:
   - Create repository on Elwood-Research org using gh CLI
   - Push all commits
   - Verify repository is public
   - Test that all files are accessible

**Deliverables**:
- Public GitHub repository with all study files
- Clean git history
- Informative README
- Accessible final PDF

**Success Criteria**:
- Repository created on Elwood-Research organization
- All files committed and pushed
- Repository is public
- README is clear and informative
- Final PDF is explicitly included (not gitignored)

---

## Quality Control

### Throughout All Phases:
- Document all decisions and assumptions
- Use human-readable variable labels in all outputs
- Never use raw NHANES variable names (SEQN, LBXCOT, etc.) in manuscript text, tables, or figures
- Apply |z| > 4 outlier rule for continuous variables
- Exclude categorical levels with <5% membership
- Account for complex survey design (weights, strata, PSU)
- Track progress in STATE.md
- Ensure reproducibility of all analyses

### Phase Transitions:
- Each phase must meet its success criteria before proceeding
- Update STATE.md after each phase completion
- Document any deviations from planned approach

---

## Risk Mitigation

### Known Challenges:

1. **HSQ/SMQ Missing Documentation**
   - **Risk**: Variable names or coding may differ from expected
   - **Mitigation**: Verify in Phase 2-3, cross-reference NHANES website, document assumptions

2. **Sample Size with Biomarker Data**
   - **Risk**: Limited cycles with COT may reduce power
   - **Mitigation**: Power analysis in Phase 3, consider pooling cycles or fallback to self-report

3. **Count Data Model Complexity**
   - **Risk**: Unhealthy days may require complex models (zero-inflated, negative binomial)
   - **Mitigation**: Test model assumptions, compare model fit, document choice

4. **Interaction Detection**
   - **Risk**: Interaction effects may be small and difficult to detect
   - **Mitigation**: Adequate sample size, stratified analyses, visualization

---

## Success Metrics

### Study-Level Success:
- All phases completed within quality gates
- Publication-quality manuscript produced
- All analyses reproducible
- Study publicly available on GitHub
- Findings contribute new knowledge on age-dependent nicotine effects

### Scientific Contribution:
- Novel evidence on age × nicotine interaction for HRQOL
- Informs age-targeted tobacco control strategies
- Demonstrates interaction testing in cross-sectional research
- Uses objective biomarker validation of nicotine exposure

---

## Timeline Summary

**Start Date**: 2026-02-02

**Estimated Completion**: 6-8 weeks from start

**Milestones**:
- Week 2: Literature review complete
- Week 3: Research plan and hypotheses finalized
- Week 4: Methods documentation complete
- Week 7: Analysis complete with tables/figures
- Week 8: Manuscript drafted and compiled
- Week 9: Published to GitHub

**Current Status**: Foundation complete, ready for literature phase

---

**Note**: This roadmap is a living document and may be updated as the study progresses. All major deviations from the plan will be documented in STATE.md with justification.
