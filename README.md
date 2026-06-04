# Canadian Retail Sales Analytics

End-to-end retail analytics project covering data generation, ETL pipeline, SQL analysis, and Power BI dashboard — built to demonstrate data analyst skills in a real-world retail context.

**By Nadi Aung Lin** — Seneca Polytechnic, Computer Programming & Analysis

---

## Project Overview

Analyzes 3 years of synthetic retail sales data (60,763 transactions) across 7 Canadian store locations, uncovering insights around revenue trends, store performance, product profitability, and customer behaviour.

---

## Key Insights

- Eaton Centre generates **59% more revenue** than the lowest-performing store
- **Wellness** is the top revenue category; **Hair** has the highest profit margin (77.9%)
- Q4 accounts for approximately **35% of annual revenue** — holiday season is critical
- Revenue has plateaued at ~$607K/year — AOV stagnation is the primary driver
- Weekday transactions slightly outperform weekends on average order value

---

## Dashboard Preview

### Executive Summary
![Executive Summary](sample_output/dashboard1.png)

### Revenue Trends
![Revenue Trends](sample_output/dashboard2.png)

### Store & Product Performance
![Store & Product Performance](sample_output/dashboard3.png)

---

## Tech Stack

| Layer | Tools |
|---|---|
| Data generation | Python, NumPy, pandas |
| ETL pipeline | Python, pandas |
| SQL analysis | SQLite (12 analytical queries) |
| Visualization | Power BI Desktop |
| Version control | Git, GitHub |

---

## Project Structure

```
retail-analytics/
├── src/
│   ├── data_generator.py   # Generates realistic 3-year retail dataset
│   └── etl.py              # ETL pipeline — clean, transform, load
├── sql/
│   └── analysis.sql        # 12 SQL queries (CTEs, window functions, JOINs)
├── data/
│   ├── transactions.csv    # 60,763 transaction records
│   ├── stores.csv          # 7 store locations
│   ├── products.csv        # 16 products across 5 categories
│   ├── customers.csv       # 2,000 customer profiles
│   └── processed/          # ETL output tables for Power BI
├── powerbi/
│   └── retail_dashboard.pbix  # Power BI dashboard file
├── insights_report.md      # Written analysis and recommendations
└── README.md
```

---

## Setup & Usage

```bash
git clone https://github.com/NadiLin8/retail-analytics.git
cd retail-analytics

pip install -r requirements.txt

# Step 1: Generate dataset
python src/data_generator.py

# Step 2: Run ETL pipeline
python src/etl.py

# Step 3: Open Power BI dashboard
# Open powerbi/retail_dashboard.pbix in Power BI Desktop
# Refresh data source to point to your local data/processed/ folder
```

---

## SQL Highlights

```sql
-- Store revenue with window function ranking
SELECT
    s.store_name,
    ROUND(SUM(t.revenue), 2) AS total_revenue,
    RANK() OVER (ORDER BY SUM(t.revenue) DESC) AS revenue_rank
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
GROUP BY s.store_name
ORDER BY total_revenue DESC;

-- Rolling 3-month revenue average (CTE + window)
WITH monthly AS (
    SELECT year, month, ROUND(SUM(revenue), 2) AS monthly_revenue
    FROM transactions GROUP BY year, month
)
SELECT year, month, monthly_revenue,
    ROUND(AVG(monthly_revenue) OVER (
        ORDER BY year, month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_3mo_avg
FROM monthly ORDER BY year, month;
```

---

## Power BI Dashboard

The dashboard includes 7 report pages:

| Page | Visuals |
|---|---|
| Executive Summary | Revenue KPI cards, YoY comparison, profit margin gauge |
| Revenue Trends | Monthly line chart, seasonal annotations, Q4 highlight |
| Store Performance | Ranked bar chart, map visual, store comparison table |
| Product Analysis | Category donut, top 10 products table, margin heatmap |
| Customer Segments | Age group revenue bars, member vs non-member split |
| Discount Analysis | Discount tier impact on margin, transaction volume |
| YoY Growth | Store-level growth waterfall chart |

---

## Seneca CPA Skills Demonstrated

| Course | Applied in |
|---|---|
| Database Systems | Relational schema design, JOIN operations |
| Advanced Database Services | CTEs, window functions, GROUP BY aggregation |
| Stored Procedures / Oracle PL/SQL | Complex multi-step SQL query logic |
| OOP in C++ | Python class design (RetailDataGenerator, RetailETL) |
| Data Structures & Algorithms | Sorting, ranking, aggregation algorithms |
| Software Analysis & Design | Modular ETL pipeline architecture |
| Software Testing | Data validation and cleaning in ETL |
