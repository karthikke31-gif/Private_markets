import pandas as pd

file_path = "data/raw/messy_private_markets_dataset.xlsx"

firms = pd.read_excel(file_path, sheet_name="Raw_Firms")
funds = pd.read_excel(file_path, sheet_name="Raw_Funds")
deals = pd.read_excel(file_path, sheet_name="Raw_Deals")

print("Firms:", firms.shape)
print("Funds:", funds.shape)
print("Deals:", deals.shape)

print("\nFirms Sample")
print(firms.head())

print("\nMissing Values")
print(firms.isnull().sum())

# Save copies
firms.to_csv("data/processed/firms_raw.csv", index=False)
funds.to_csv("data/processed/funds_raw.csv", index=False)
deals.to_csv("data/processed/deals_raw.csv", index=False)