-- =====================================================
-- BlueStock Mutual Fund Database Schema
-- =====================================================

PRAGMA foreign_keys = ON;

--------------------------------------------------------
-- Dimension Table : Fund
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS dim_fund (

    fund_id INTEGER PRIMARY KEY AUTOINCREMENT,

    amfi_code INTEGER UNIQUE NOT NULL,

    scheme_name TEXT NOT NULL,

    fund_house TEXT,

    category TEXT

);

--------------------------------------------------------
-- Dimension Table : Date
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS dim_date (

    date_id INTEGER PRIMARY KEY AUTOINCREMENT,

    full_date DATE UNIQUE,

    day INTEGER,

    month INTEGER,

    quarter INTEGER,

    year INTEGER

);

--------------------------------------------------------
-- Fact Table : NAV
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_nav (

    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_id INTEGER,

    date_id INTEGER,

    nav REAL NOT NULL,

    FOREIGN KEY (fund_id)
        REFERENCES dim_fund(fund_id),

    FOREIGN KEY (date_id)
        REFERENCES dim_date(date_id)

);

--------------------------------------------------------
-- Fact Table : Transactions
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_transactions (

    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_id INTEGER,

    date_id INTEGER,

    transaction_type TEXT,

    amount REAL,

    investor_state TEXT,

    kyc_status TEXT,

    FOREIGN KEY (fund_id)
        REFERENCES dim_fund(fund_id),

    FOREIGN KEY (date_id)
        REFERENCES dim_date(date_id)

);

--------------------------------------------------------
-- Fact Table : Performance
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_performance (

    performance_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_id INTEGER,

    expense_ratio REAL,

    return_1yr REAL,

    return_3yr REAL,

    return_5yr REAL,

    FOREIGN KEY (fund_id)
        REFERENCES dim_fund(fund_id)

);

--------------------------------------------------------
-- Fact Table : AUM
--------------------------------------------------------

CREATE TABLE IF NOT EXISTS fact_aum (

    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_id INTEGER,

    date_id INTEGER,

    aum REAL,

    FOREIGN KEY (fund_id)
        REFERENCES dim_fund(fund_id),

    FOREIGN KEY (date_id)
        REFERENCES dim_date(date_id)

);