import pandas as pd
import sqlite3
from pathlib import Path

# ==========================================================
# Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data" / "processed"
SQL_DIR = PROJECT_ROOT / "sql"

DB_PATH = PROJECT_ROOT / "bluestock_mf.db"

# ==========================================================
# Connect Database
# ==========================================================

print("=" * 60)
print("CREATING SQLITE DATABASE")
print("=" * 60)

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

print(f"Database created at:\n{DB_PATH}")

# ==========================================================
# Execute Schema
# ==========================================================

schema_file = SQL_DIR / "schema.sql"

with open(schema_file, "r", encoding="utf-8") as file:
    schema = file.read()

cursor.executescript(schema)

print("\nSchema loaded successfully.")

# ==========================================================
# Files to Import
# ==========================================================

tables = {

    "dim_fund": "01_fund_master.csv",

    "fact_nav": "02_nav_history.csv",

    "fact_aum": "03_aum_by_fund_house.csv",

    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",

    "category_inflows": "05_category_inflows.csv",

    "industry_folio_count": "06_industry_folio_count.csv",

    "fact_performance": "07_scheme_performance.csv",

    "fact_transactions": "08_investor_transactions.csv",

    "portfolio_holdings": "09_portfolio_holdings.csv",

    "benchmark_indices": "10_benchmark_indices.csv"

}

# ==========================================================
# Load CSV Files
# ==========================================================

print("\nLoading CSV files into SQLite...\n")

for table_name, csv_file in tables.items():

    file_path = DATA_DIR / csv_file

    print(f"Loading {csv_file}")

    df = pd.read_csv(file_path)

    df.to_sql(

        table_name,

        conn,

        if_exists="replace",

        index=False

    )

    print(f"Loaded -> {table_name} ({len(df)} rows)")

# ==========================================================
# Verify Row Counts
# ==========================================================

print("\n")
print("=" * 60)
print("VERIFYING TABLES")
print("=" * 60)

for table in tables.keys():

    cursor.execute(

        f"SELECT COUNT(*) FROM {table}"

    )

    count = cursor.fetchone()[0]

    print(f"{table:<25} {count} rows")

# ==========================================================
# Close Database
# ==========================================================

conn.commit()

conn.close()

print("\n")
print("=" * 60)
print("DATABASE LOADED SUCCESSFULLY")
print("=" * 60)