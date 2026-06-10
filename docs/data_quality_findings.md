# Data Quality Findings

## Dataset Overview

| Dataset | Records |
|----------|----------|
| Firms | 28 |
| Funds | 28 |
| Deals | 29 |

---

## Missing Values

### Firms

| Column | Missing Count |
|----------|----------|
| latest_fund_size | 1 |
| notes | 20 |

Observation:

- latest_fund_size requires investigation
- notes field is optional and not critical

---

## Duplicate Analysis

System duplicates found: 0

Business duplicates identified:

| Original Values | Standardized Value |
|----------------|------------------|
| BlackStone | Blackstone |
| kkr & co. | KKR |
| The Carlyle Group | Carlyle Group |
| Apollo Global Mgmt. | Apollo Global Management |
| TPG Inc | TPG |
| Warburg Pincus LLC | Warburg Pincus |
| Bain Capital LP | Bain Capital |
| General Atlantic LLC | General Atlantic |
| ACCEL | Accel |
| SoftBank Vision Fund II | SoftBank Vision Fund |
| Advent Intl. | Advent International |
| Everstone Capital Advisors | Everstone Capital |
| Chrys Capital | ChrysCapital |

Observation:

Dataset contains multiple representations of the same entity.

---

## Data Type Issues

Columns stored as text:

- founded_year
- aum
- latest_fund_size

These require conversion into numeric formats.

---

## Currency Standardization Issues

Examples:

| Raw Value |
|------------|
| $1.2T |
| 1,200,000,000,000 |
| $664bn |
| 664B |
| USD 785bn |
| $785b |

Observation:

AUM values are represented in multiple formats and require normalization.

---

## Location Standardization Issues

Examples:

| Raw Value |
|------------|
| New York, USA |
| New York, US |
| New York, United States |
| Washington DC |
| Washington, D.C. |

Observation:

Location naming conventions are inconsistent.

---

## Date Standardization Issues

Expected issue in Funds and Deals datasets.

Need conversion into:

YYYY-MM-DD

format.

---

## Recommended Actions

1. Standardize firm names
2. Standardize locations
3. Normalize currencies
4. Convert dates
5. Create unique firm IDs
6. Create QA validation rules
7. Generate audit trail


-- 

## Funds Dataset Issues

- Missing fund_size: 1
- Missing geography: 1
- Missing notes: 24
- Duplicate fund names: 0

## Deals Dataset Issues

- Missing deal_type: 1
- Missing deal_value: 2
- Missing currency: 1
- Missing notes: 27
- Duplicate acquirer entities: 2

## Date Standardization

Multiple date formats identified:

- YYYY-MM-DD
- DD Mon YYYY
- YYYY/MM/DD
- DD/MM/YYYY

Action:
Converted all dates into standard datetime format.

-- 
## Additional SQL Validation Findings

### Entity Resolution Issues

Examples:

- Blackstone / BlackStone
- Everstone Capital / Everstone Capital Advisors
- KKR / kkr & co.

### Geography Standardization Issues

Examples:

- Worldwide
- US / Global
- India / SEA

### Deal Value Standardization Issues

Deal values stored as text:

- $500m
- $1.2bn
- undisclosed

Numeric conversion required before aggregation.