-- ==========================================================
-- BlueStock Mutual Fund Analytical Queries
-- ==========================================================

------------------------------------------------------------
-- 1. Top 5 Funds by AUM
------------------------------------------------------------

SELECT *
FROM fact_aum
ORDER BY aum DESC
LIMIT 5;

------------------------------------------------------------
-- 2. Average NAV per Month
------------------------------------------------------------

SELECT
    strftime('%Y-%m', date) AS month,
    AVG(nav) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

------------------------------------------------------------
-- 3. SIP Year-over-Year Growth
------------------------------------------------------------

SELECT
    year,
    SUM(monthly_sip_inflow_cr) AS total_sip
FROM monthly_sip_inflows
GROUP BY year
ORDER BY year;

------------------------------------------------------------
-- 4. Transactions by State
------------------------------------------------------------

SELECT
    investor_state,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY investor_state
ORDER BY total_transactions DESC;

------------------------------------------------------------
-- 5. Funds with Expense Ratio < 1%
------------------------------------------------------------

SELECT
    scheme_name,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

------------------------------------------------------------
-- 6. Top 10 Funds by 5-Year Return
------------------------------------------------------------

SELECT
    scheme_name,
    return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;

------------------------------------------------------------
-- 7. Average Expense Ratio
------------------------------------------------------------

SELECT
    AVG(expense_ratio_pct) AS average_expense_ratio
FROM fact_performance;

------------------------------------------------------------
-- 8. Total Redemption Amount
------------------------------------------------------------

SELECT
    SUM(amount_inr) AS redemption_amount
FROM fact_transactions
WHERE transaction_type='Redemption';

------------------------------------------------------------
-- 9. Total Number of Funds by Category
------------------------------------------------------------

SELECT
    category,
    COUNT(*) AS total_funds
FROM dim_fund
GROUP BY category
ORDER BY total_funds DESC;

------------------------------------------------------------
-- 10. Highest NAV Recorded
------------------------------------------------------------

SELECT
    amfi_code,
    MAX(nav) AS highest_nav
FROM fact_nav
GROUP BY amfi_code
ORDER BY highest_nav DESC;