-- ============================================================
-- analysis.sql — Canadian Retail Sales Analysis
-- ============================================================
-- Author  : Nadi Aung Lin
-- Dataset : 60,763 transactions across 7 stores (2022–2024)
-- Tools   : SQLite / PostgreSQL compatible
--
-- Seneca CPA skills demonstrated:
--   - Complex JOIN operations (Advanced Database Services)
--   - Window functions and CTEs (Advanced SQL)
--   - Aggregation and GROUP BY (Database Systems)
--   - Stored procedure logic (Oracle PL/SQL)
-- ============================================================


-- ── 1. OVERALL KPI SUMMARY ──────────────────────────────────
-- High-level business metrics for the full period

SELECT
    COUNT(*)                                        AS total_transactions,
    ROUND(SUM(revenue), 2)                          AS total_revenue,
    ROUND(SUM(gross_profit), 2)                     AS total_profit,
    ROUND(SUM(gross_profit) / SUM(revenue) * 100, 1) AS profit_margin_pct,
    ROUND(AVG(revenue), 2)                          AS avg_order_value,
    SUM(quantity)                                   AS total_units_sold,
    COUNT(DISTINCT store_id)                        AS active_stores,
    COUNT(DISTINCT product_id)                      AS active_products
FROM transactions;


-- ── 2. YEAR-OVER-YEAR REVENUE GROWTH ────────────────────────
-- Compare annual performance to track business growth

SELECT
    year,
    ROUND(SUM(revenue), 2)                                        AS annual_revenue,
    ROUND(SUM(gross_profit), 2)                                   AS annual_profit,
    COUNT(*)                                                      AS transactions,
    ROUND(AVG(revenue), 2)                                        AS avg_order_value,
    ROUND(
        (SUM(revenue) - LAG(SUM(revenue)) OVER (ORDER BY year))
        / LAG(SUM(revenue)) OVER (ORDER BY year) * 100, 1
    )                                                             AS yoy_growth_pct
FROM transactions
GROUP BY year
ORDER BY year;


-- ── 3. MONTHLY REVENUE TREND ────────────────────────────────
-- Identify seasonal patterns and peak trading periods

SELECT
    year,
    month,
    month_name,
    quarter,
    ROUND(SUM(revenue), 2)         AS monthly_revenue,
    ROUND(SUM(gross_profit), 2)    AS monthly_profit,
    COUNT(*)                       AS transactions,
    ROUND(AVG(revenue), 2)         AS avg_order_value
FROM transactions
GROUP BY year, month, month_name, quarter
ORDER BY year, month;


-- ── 4. STORE PERFORMANCE RANKING ────────────────────────────
-- Rank stores by revenue using window functions

SELECT
    t.store_id,
    s.store_name,
    s.city,
    s.province,
    ROUND(SUM(t.revenue), 2)                               AS total_revenue,
    ROUND(SUM(t.gross_profit), 2)                          AS total_profit,
    COUNT(*)                                               AS total_transactions,
    ROUND(AVG(t.revenue), 2)                               AS avg_order_value,
    ROUND(AVG(t.discount_pct), 1)                          AS avg_discount_pct,
    ROUND(SUM(t.gross_profit) / SUM(t.revenue) * 100, 1)  AS profit_margin_pct,
    RANK() OVER (ORDER BY SUM(t.revenue) DESC)             AS revenue_rank
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
GROUP BY t.store_id, s.store_name, s.city, s.province
ORDER BY total_revenue DESC;


-- ── 5. PRODUCT CATEGORY ANALYSIS ────────────────────────────
-- Revenue, margin, and units by category

SELECT
    p.category,
    ROUND(SUM(t.revenue), 2)                              AS total_revenue,
    SUM(t.quantity)                                       AS total_units,
    ROUND(SUM(t.gross_profit), 2)                         AS total_profit,
    ROUND(SUM(t.gross_profit) / SUM(t.revenue) * 100, 1) AS profit_margin_pct,
    ROUND(AVG(t.discount_pct), 1)                         AS avg_discount_pct,
    COUNT(*)                                              AS transactions
FROM transactions t
JOIN products p ON t.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


-- ── 6. TOP 10 PRODUCTS BY REVENUE ───────────────────────────

SELECT
    p.product_name,
    p.category,
    p.unit_price,
    ROUND(SUM(t.revenue), 2)    AS total_revenue,
    SUM(t.quantity)             AS units_sold,
    ROUND(AVG(t.discount_pct), 1) AS avg_discount_pct,
    RANK() OVER (ORDER BY SUM(t.revenue) DESC) AS rank
FROM transactions t
JOIN products p ON t.product_id = p.product_id
GROUP BY p.product_name, p.category, p.unit_price
ORDER BY total_revenue DESC
LIMIT 10;


-- ── 7. WEEKEND VS WEEKDAY PERFORMANCE ───────────────────────
-- Understand traffic patterns for staffing decisions

SELECT
    CASE WHEN is_weekend = 1 THEN 'Weekend' ELSE 'Weekday' END AS day_type,
    COUNT(*)                       AS total_transactions,
    ROUND(SUM(revenue), 2)         AS total_revenue,
    ROUND(AVG(revenue), 2)         AS avg_order_value,
    ROUND(AVG(quantity), 2)        AS avg_units_per_transaction
FROM transactions
GROUP BY is_weekend
ORDER BY total_revenue DESC;


-- ── 8. DISCOUNT IMPACT ANALYSIS ─────────────────────────────
-- How discounting affects revenue and profit

SELECT
    CASE
        WHEN discount_pct = 0  THEN 'No Discount'
        WHEN discount_pct = 10 THEN '10% Off'
        WHEN discount_pct = 20 THEN '20% Off'
        WHEN discount_pct = 30 THEN '30% Off'
        ELSE 'Other'
    END                                                    AS discount_tier,
    COUNT(*)                                               AS transactions,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM transactions), 1) AS pct_of_transactions,
    ROUND(SUM(revenue), 2)                                 AS total_revenue,
    ROUND(AVG(revenue), 2)                                 AS avg_order_value,
    ROUND(SUM(gross_profit) / SUM(revenue) * 100, 1)       AS profit_margin_pct
FROM transactions
GROUP BY discount_tier
ORDER BY discount_tier;


-- ── 9. CUSTOMER SEGMENT REVENUE ─────────────────────────────
-- Revenue by age group and membership status

SELECT
    c.age_group,
    CASE WHEN c.member = 1 THEN 'Member' ELSE 'Non-Member' END AS member_status,
    COUNT(*)                       AS transactions,
    ROUND(SUM(t.revenue), 2)       AS total_revenue,
    ROUND(AVG(t.revenue), 2)       AS avg_order_value
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
GROUP BY c.age_group, c.member
ORDER BY c.age_group, c.member DESC;


-- ── 10. QUARTERLY REVENUE BY STORE (PIVOT-STYLE) ────────────
-- Cross-tab of store vs quarter performance using CASE

SELECT
    s.store_name,
    ROUND(SUM(CASE WHEN t.quarter = 'Q1' THEN t.revenue ELSE 0 END), 2) AS Q1,
    ROUND(SUM(CASE WHEN t.quarter = 'Q2' THEN t.revenue ELSE 0 END), 2) AS Q2,
    ROUND(SUM(CASE WHEN t.quarter = 'Q3' THEN t.revenue ELSE 0 END), 2) AS Q3,
    ROUND(SUM(CASE WHEN t.quarter = 'Q4' THEN t.revenue ELSE 0 END), 2) AS Q4,
    ROUND(SUM(t.revenue), 2)                                             AS annual_total
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
WHERE t.year = 2024
GROUP BY s.store_name
ORDER BY annual_total DESC;


-- ── 11. ROLLING 3-MONTH REVENUE (CTE + WINDOW) ──────────────
-- Moving average to smooth seasonal noise

WITH monthly AS (
    SELECT
        year,
        month,
        ROUND(SUM(revenue), 2) AS monthly_revenue
    FROM transactions
    GROUP BY year, month
)
SELECT
    year,
    month,
    monthly_revenue,
    ROUND(
        AVG(monthly_revenue) OVER (
            ORDER BY year, month
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 2
    ) AS rolling_3mo_avg
FROM monthly
ORDER BY year, month;


-- ── 12. STORE REVENUE CONTRIBUTION % ───────────────────────

SELECT
    s.store_name,
    ROUND(SUM(t.revenue), 2) AS store_revenue,
    ROUND(
        SUM(t.revenue) / SUM(SUM(t.revenue)) OVER () * 100, 1
    ) AS revenue_share_pct
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
GROUP BY s.store_name
ORDER BY store_revenue DESC;
