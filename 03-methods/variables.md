# Variables and Operational Definitions

## Guiding rule for reporting
- Raw NHANES variable codes will not appear in the manuscript text, tables, or figures. This file contains the code-to-label mapping for reproducibility.

## Analysis cycles
- NHANES 2005-2012 (cycles D, E, F, G).

## Merge key
| Dataset | Variable | Label | Notes |
|---|---|---|---|
| Demographics | SEQN | Participant ID | Merge key across all datasets |

## Primary exposure
| Dataset | Variable | Label | Coding |
|---|---|---|---|
| Recent tobacco/nicotine use | SMQ680 | Any nicotine-containing product use (past 5 days) | Yes/No; non-substantive responses treated as missing |

Operationalization:
- **Nicotine use = Yes** if the respondent reports any nicotine-containing product use in the past 5 days.
- **Nicotine use = No** otherwise.

Notes:
- Question wording includes combustible products, smokeless products, and nicotine replacement therapy products.

## Effect modifier
| Dataset | Variable | Label | Coding |
|---|---|---|---|
| Demographics | RIDAGEYR | Age (years) | Continuous; centered at weighted mean |

## Outcomes (CDC Healthy Days)
| Dataset | Variable | Label | Coding |
|---|---|---|---|
| Current health status | HSQ470 | Physically unhealthy days (past 30 days) | Integer 0-30; non-substantive responses treated as missing |
| Current health status | HSQ480 | Mentally unhealthy days (past 30 days) | Integer 0-30; non-substantive responses treated as missing |

## Core covariates
| Dataset | Variable | Label | Notes |
|---|---|---|---|
| Demographics | RIAGENDR | Sex | Categorical |
| Demographics | RIDRETH1 | Race/ethnicity | Categorical; levels with <5% weighted membership excluded |
| Demographics | DMDEDUC2 | Education level | Adult education item; levels with <5% weighted membership excluded |
| Demographics | INDFMPIR | Poverty income ratio | Continuous; screened for outliers |
| Demographics | SDDSRVYR | NHANES survey cycle indicator | Used to derive cycle dummies for pooled analyses |

## Survey design variables
| Dataset | Variable | Label | Notes |
|---|---|---|---|
| Demographics | WTINT2YR | Interview sample weight | Pooled weight = WTINT2YR / 4 cycles |
| Demographics | SDMVPSU | Survey PSU | Cluster for robust variance estimation |
| Demographics | SDMVSTRA | Survey stratum | Used for descriptive reporting; retained for completeness checks |
