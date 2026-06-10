import pandas as pd
from sqlalchemy import create_engine

# Read cleaned files
firms = pd.read_csv("data/processed/firms_clean.csv")
funds = pd.read_csv("data/processed/funds_clean.csv")
deals = pd.read_csv("data/processed/deals_clean.csv")

# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://kiran@localhost/private_markets"
)

# Load tables
firms.to_sql("firms", engine, if_exists="replace", index=False)
funds.to_sql("funds", engine, if_exists="replace", index=False)
deals.to_sql("deals", engine, if_exists="replace", index=False)

print("Data loaded successfully into PostgreSQL")