# BlueStock Mutual Fund Data Dictionary

---

## 1. dim_fund

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| amfi_code | INTEGER | Unique AMFI Scheme Code | 01_fund_master.csv |
| scheme_name | TEXT | Mutual Fund Scheme Name | 01_fund_master.csv |
| fund_house | TEXT | AMC Name | 01_fund_master.csv |
| category | TEXT | Fund Category | 01_fund_master.csv |

---

## 2. fact_nav

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| amfi_code | INTEGER | Fund Identifier | 02_nav_history.csv |
| date | DATE | NAV Date | 02_nav_history.csv |
| nav | REAL | Net Asset Value | 02_nav_history.csv |

---

## 3. fact_aum

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| fund_house | TEXT | AMC Name | 03_aum_by_fund_house.csv |
| aum | REAL | Assets Under Management | 03_aum_by_fund_house.csv |

---

## 4. monthly_sip_inflows

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| year | INTEGER | Financial Year | 04_monthly_sip_inflows.csv |
| monthly_sip_inflow_cr | REAL | Monthly SIP Inflow (Crores) | 04_monthly_sip_inflows.csv |

---

## 5. category_inflows

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| category | TEXT | Mutual Fund Category | 05_category_inflows.csv |
| inflow | REAL | Net Inflow | 05_category_inflows.csv |

---

## 6. industry_folio_count

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| category | TEXT | Category Name | 06_industry_folio_count.csv |
| folio_count | INTEGER | Number of Investor Folios | 06_industry_folio_count.csv |

---

## 7. fact_performance

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| scheme_name | TEXT | Fund Name | 07_scheme_performance.csv |
| expense_ratio_pct | REAL | Expense Ratio (%) | 07_scheme_performance.csv |
| return_1yr_pct | REAL | 1-Year Return (%) | 07_scheme_performance.csv |
| return_3yr_pct | REAL | 3-Year Return (%) | 07_scheme_performance.csv |
| return_5yr_pct | REAL | 5-Year Return (%) | 07_scheme_performance.csv |

---

## 8. fact_transactions

| Column | Data Type | Description | Source |
|----------|-----------|-------------|--------|
| transaction_date | DATE | Transaction Date | 08_investor_transactions.csv |
| transaction_type | TEXT | SIP/Lumpsum/Redemption | 08_investor_transactions.csv |
| amount_inr | REAL | Transaction Amount | 08_investor_transactions.csv |
| investor_state | TEXT | Investor State | 08_investor_transactions.csv |
| kyc_status | TEXT | KYC Verification Status | 08_investor_transactions.csv |

---

## 9. portfolio_holdings

Contains portfolio holdings of each mutual fund.

Source:
09_portfolio_holdings.csv

---

## 10. benchmark_indices

Contains benchmark index information.

Source:
10_benchmark_indices.csv