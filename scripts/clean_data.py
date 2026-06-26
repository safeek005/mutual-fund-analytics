import pandas as pd
from pathlib import Path

# ==========================================================
# Paths
# ==========================================================

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

PROCESSED_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("BLUESTOCK MUTUAL FUND DATA CLEANING")
print("=" * 60)

# ==========================================================
# Helper Functions
# ==========================================================

def load_csv(filename):
    """
    Read a CSV file from data/raw
    """
    path = RAW_DIR / filename

    print(f"\nReading {filename}...")

    df = pd.read_csv(path)

    print(f"Rows    : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    return df


def save_csv(df, filename):
    """
    Save cleaned dataframe into processed folder
    """

    output = PROCESSED_DIR / filename

    df.to_csv(output, index=False)

    print(f"Saved -> {filename}")


def remove_duplicates(df, name):

    before = len(df)

    df = df.drop_duplicates()

    removed = before - len(df)

    print(f"{name}: Removed {removed} duplicate rows")

    return df


def show_missing(df, name):

    print(f"\nMissing values in {name}")

    print(df.isnull().sum())


# ==========================================================
# Load all datasets
# ==========================================================

fund_master = load_csv("01_fund_master.csv")

nav_history = load_csv("02_nav_history.csv")

aum = load_csv("03_aum_by_fund_house.csv")

sip = load_csv("04_monthly_sip_inflows.csv")

category = load_csv("05_category_inflows.csv")

folio = load_csv("06_industry_folio_count.csv")

performance = load_csv("07_scheme_performance.csv")

transactions = load_csv("08_investor_transactions.csv")

portfolio = load_csv("09_portfolio_holdings.csv")

benchmark = load_csv("10_benchmark_indices.csv")

print("\nAll datasets loaded successfully.")

# ==========================================================
# Inspect columns
# ==========================================================

print("\n")
print("=" * 60)
print("COLUMN NAMES")
print("=" * 60)

datasets = {
    "Fund Master": fund_master,
    "NAV History": nav_history,
    "AUM": aum,
    "SIP": sip,
    "Category": category,
    "Folio": folio,
    "Performance": performance,
    "Transactions": transactions,
    "Portfolio": portfolio,
    "Benchmark": benchmark
}

for name, df in datasets.items():

    print(f"\n{name}")

    print(list(df.columns))

# ==========================================================
# Generic Cleaning (applied to all datasets)
# ==========================================================

for name, df in datasets.items():

    print(f"\nCleaning {name}")

    show_missing(df, name)

    datasets[name] = remove_duplicates(df, name)

print("\nGeneric cleaning completed.")

# ==========================================================
# 01 FUND MASTER
# ==========================================================

print("\nCleaning Fund Master...")

fund_master = datasets["Fund Master"]

fund_master.columns = (
    fund_master.columns
    .str.strip()
)

fund_master = fund_master.drop_duplicates()

save_csv(
    fund_master,
    "01_fund_master.csv"
)

print("Fund Master cleaned.")

# ==========================================================
# 02 NAV HISTORY
# ==========================================================

print("\nCleaning NAV History...")

nav_history = datasets["NAV History"]

print(nav_history.head())

print("\nColumns in NAV History")

print(nav_history.columns.tolist())

# ==========================================================
# 02 NAV HISTORY
# ==========================================================

print("\nCleaning NAV History...")

nav_history = datasets["NAV History"]

# Convert date
nav_history["date"] = pd.to_datetime(
    nav_history["date"],
    errors="coerce"
)

# Remove invalid dates
nav_history = nav_history.dropna(subset=["date"])

# Sort
nav_history = nav_history.sort_values(
    ["amfi_code", "date"]
)

# Remove duplicates
nav_history = nav_history.drop_duplicates()

# Forward fill NAV
nav_history["nav"] = (
    nav_history
    .groupby("amfi_code")["nav"]
    .ffill()
)

# Keep only valid NAV
nav_history = nav_history[
    nav_history["nav"] > 0
]

save_csv(
    nav_history,
    "02_nav_history.csv"
)

print("NAV History cleaned.")

# ==========================================================
# 03 AUM
# ==========================================================

print("\nCleaning AUM...")

aum = datasets["AUM"]

aum = aum.drop_duplicates()

save_csv(
    aum,
    "03_aum_by_fund_house.csv"
)

# ==========================================================
# 04 SIP
# ==========================================================

print("\nCleaning Monthly SIP...")

sip = datasets["SIP"]

sip = sip.drop_duplicates()

save_csv(
    sip,
    "04_monthly_sip_inflows.csv"
)

# ==========================================================
# 05 CATEGORY
# ==========================================================

print("\nCleaning Category Inflows...")

category = datasets["Category"]

category = category.drop_duplicates()

save_csv(
    category,
    "05_category_inflows.csv"
)

# ==========================================================
# 06 FOLIO
# ==========================================================

print("\nCleaning Industry Folio Count...")

folio = datasets["Folio"]

folio = folio.drop_duplicates()

save_csv(
    folio,
    "06_industry_folio_count.csv"
)

# ==========================================================
# 07 PERFORMANCE
# ==========================================================

print("\nCleaning Scheme Performance...")

performance = datasets["Performance"]

performance = performance.drop_duplicates()

return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_columns:

    performance[col] = pd.to_numeric(
        performance[col],
        errors="coerce"
    )

# Expense Ratio
performance["expense_ratio_pct"] = pd.to_numeric(
    performance["expense_ratio_pct"],
    errors="coerce"
)

invalid_expense = performance[
    ~performance["expense_ratio_pct"].between(0.1, 2.5)
]

invalid_expense.to_csv(
    REPORT_DIR / "invalid_expense_ratio.csv",
    index=False
)

performance = performance[
    performance["expense_ratio_pct"].between(0.1, 2.5)
]

# Flag return anomalies

anomalies = performance[
    (performance["return_1yr_pct"] > 200) |
    (performance["return_1yr_pct"] < -100)
]

anomalies.to_csv(
    REPORT_DIR / "performance_anomalies.csv",
    index=False
)

save_csv(
    performance,
    "07_scheme_performance.csv"
)

print("Performance cleaned.")

# ==========================================================
# 08 TRANSACTIONS
# ==========================================================

print("\nCleaning Investor Transactions...")

transactions = datasets["Transactions"]

transactions = transactions.drop_duplicates()

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    errors="coerce"
)

transactions = transactions.dropna(
    subset=["transaction_date"]
)

transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"],
    errors="coerce"
)

transactions = transactions[
    transactions["amount_inr"] > 0
]

mapping = {
    "sip": "SIP",
    "SIP": "SIP",
    "Systematic Investment Plan": "SIP",

    "lumpsum": "Lumpsum",
    "Lump Sum": "Lumpsum",
    "LumpSum": "Lumpsum",

    "redeem": "Redemption",
    "redemption": "Redemption",
    "Redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"]
    .astype(str)
    .str.strip()
    .replace(mapping)
)

allowed = [
    "Verified",
    "Pending",
    "Rejected"
]

invalid_kyc = transactions[
    ~transactions["kyc_status"].isin(allowed)
]

invalid_kyc.to_csv(
    REPORT_DIR / "invalid_kyc.csv",
    index=False
)

transactions = transactions[
    transactions["kyc_status"].isin(allowed)
]

save_csv(
    transactions,
    "08_investor_transactions.csv"
)

print("Transactions cleaned.")

# ==========================================================
# 09 PORTFOLIO
# ==========================================================

print("\nCleaning Portfolio Holdings...")

portfolio = datasets["Portfolio"]

portfolio = portfolio.drop_duplicates()

save_csv(
    portfolio,
    "09_portfolio_holdings.csv"
)

# ==========================================================
# 10 BENCHMARK
# ==========================================================

print("\nCleaning Benchmark Indices...")

benchmark = datasets["Benchmark"]

benchmark = benchmark.drop_duplicates()

save_csv(
    benchmark,
    "10_benchmark_indices.csv"
)

# ==========================================================
# SUMMARY
# ==========================================================

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nProcessed files saved in:")
print(PROCESSED_DIR)

print("\nValidation reports saved in:")
print(REPORT_DIR)

print("\nGenerated reports:")
print("- performance_anomalies.csv")
print("- invalid_expense_ratio.csv")
print("- invalid_kyc.csv")
