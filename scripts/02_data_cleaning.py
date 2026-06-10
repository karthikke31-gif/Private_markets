import pandas as pd
import re

def clean_aum(value):

    if pd.isna(value):
        return None

    value = str(value).lower().strip()

    value = value.replace("$", "")
    value = value.replace(",", "")
    value = value.replace("usd", "")
    value = value.replace("~", "")
    value = value.strip()

    if "t" in value:
        return float(re.sub("[^0-9.]", "", value)) * 1_000_000_000_000

    elif "bn" in value or "b" in value:
        return float(re.sub("[^0-9.]", "", value)) * 1_000_000_000

    elif "million" in value:
        return float(re.sub("[^0-9.]", "", value)) * 1_000_000

    else:
        try:
            return float(value)
        except:
            return None

firms = pd.read_csv("data/processed/firms_raw.csv")

firms["aum_clean"] = firms["aum"].apply(clean_aum)

print(firms[["firm_name", "aum", "aum_clean"]].head())

firms.to_csv("data/processed/firms_clean.csv", index=False)

print("Cleaning completed.")


firms.to_csv(
    "data/cleaned/firms_clean.csv",
    index=False
)

firms["firm_name"].nunique()
firms["firm_name"].nunique()