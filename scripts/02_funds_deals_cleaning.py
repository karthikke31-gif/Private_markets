import pandas as pd

funds = pd.read_csv("data/processed/funds_raw.csv")
deals = pd.read_csv("data/processed/deals_raw.csv")

print("Unique Fund Names:")
print(funds["fund_name"].nunique())

print("Unique Fund Names:", funds["fund_name"].nunique())

## Check Missing Values in Funds
print("\nMissing Values - Funds")
print(funds.isnull().sum())

## Check Missing Values in Deals
print("\nMissing Values - Deals")
print(deals.isnull().sum())

## Check Duplicate Fund Names
print(
    "\nDuplicate Fund Names:",
    funds["fund_name"].duplicated().sum()
)

## Check Duplicate Acquirer Names
print(
    "\nDuplicate Acquirer Names:",
    deals["acquirer"].duplicated().sum()
)


## Check Date Conversion
# for Funds

print(
    funds["announced_date"].head(10)
)

# for deals
print(
    deals["announcement_date"].head(10)
)

import pandas as pd

funds["announced_date"] = pd.to_datetime(
    funds["announced_date"],
    errors="coerce"
)

deals["announcement_date"] = pd.to_datetime(
    deals["announcement_date"],
    errors="coerce"
)

print(funds["announced_date"].dtype)
print(deals["announcement_date"].dtype)

funds.to_csv("data/processed/funds_clean.csv", index=False)
deals.to_csv("data/processed/deals_clean.csv", index=False)

print("Funds and Deals cleaning completed.")