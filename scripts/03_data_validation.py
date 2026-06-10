import pandas as pd

firms = pd.read_csv("data/processed/firms_clean.csv")

print("="*50)
print("DATA VALIDATION REPORT")
print("="*50)

# --------------------------------
# Missing Values
# --------------------------------

print("\nMissing Firm Names:")
print(firms["firm_name"].isna().sum())

print("\nMissing Source URLs:")
print(firms["source_url"].isna().sum())

print("\nMissing AUM:")
print(firms["aum_clean"].isna().sum())

print("\nMissing HQ:")
print(firms["hq"].isna().sum())

# --------------------------------
# Duplicate Firms
# --------------------------------

duplicate_firms = firms["firm_name"].duplicated().sum()

print("\nDuplicate Firms:")
print(duplicate_firms)

# --------------------------------
# Founded Year Validation
# --------------------------------

firms["founded_year"] = pd.to_numeric(
    firms["founded_year"],
    errors="coerce"
)

invalid_years = firms[
    (firms["founded_year"] < 1900) |
    (firms["founded_year"] > 2026)
]

print("\nInvalid Founded Years:")
print(len(invalid_years))

# --------------------------------
# AUM Validation
# --------------------------------

invalid_aum = firms[
    firms["aum_clean"] <= 0
]

print("\nInvalid AUM Records:")
print(len(invalid_aum))

print("\nValidation Complete")

# Create QA Status Column

firms["qa_status"] = "PASS"

# Missing AUM = REVIEW

firms.loc[
    firms["aum_clean"].isna(),
    "qa_status"
] = "REVIEW"

# Missing Firm Name = FAIL

firms.loc[
    firms["firm_name"].isna(),
    "qa_status"
] = "FAIL"

# Missing Source URL = FAIL

firms.loc[
    firms["source_url"].isna(),
    "qa_status"
] = "FAIL"

print("\nQA Status Summary")
print(firms["qa_status"].value_counts())