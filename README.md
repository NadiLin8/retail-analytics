# Canadian Retail Sales Analytics

End to end retail analytics project analyzing 60,763 transactions across 7 Canadian store locations over 3 years. Covers data generation, ETL pipeline, SQL analysis, and a 7 page Power BI dashboard — modeled after a multi location Canadian accessories and wellness retailer.

**Nadi Aung Lin** — Seneca Polytechnic, Computer Programming & Analysis

---

### Key Findings

- Eaton Centre generates 59% more revenue than the lowest performing store
- Wellness is the top revenue category; Hair has the highest profit margin at 77.9%
- Q4 accounts for approximately 35% of annual revenue — holiday season is the critical allocation window
- Revenue has plateaued at roughly $607K per year — average order value stagnation is the primary driver
- Weekday transactions slightly outperform weekends on average order value

---

### Dashboard

**Executive Summary**

![Executive Summary](sample_output/dashboard1.png)

**Revenue Trends**

![Revenue Trends](sample_output/dashboard2.png)

**Store and Product Performance**

![Store and Product Performance](sample_output/dashboard3.png)

---

### Tech Stack

| Layer | Tools |
|---|---|
| Data Generation | Python, NumPy, Pandas |
| ETL Pipeline | Python, Pandas (OOP architecture) |
| SQL Analysis | SQLite — 12 queries using CTEs, window functions, JOINs, pivots |
| Visualization | Power BI Desktop (7 report pages) |

---

### What the Pipeline Does

**Data Generation** (`src/data_generator.py`)
Generates a realistic 3 year retail dataset with seasonal multipliers (Q4 holiday spikes, summer lulls), weekend uplift, store level performance variation, and discount distribution patterns. Produces 4 tables: transactions, stores, products, and customers.

**ETL Pipeline** (`src/etl.py`)
Extracts raw CSVs, cleans and validates the data (deduplication, null handling, type casting, negative value filtering), then transforms into 7 analytical tables: fact transactions, monthly revenue, store performance, product analysis, category trends, customer segments, and year over year growth. All output tables are structured for direct import into Power BI.

**SQL Analysis** (`sql/analysis.sql`)
12 analytical queries covering: overall KPI summary, year over year revenue growth, monthly revenue trends, store performance ranking (window functions), product category analysis, top 10 products, weekend vs weekday performance, discount impact analysis, customer segment revenue, quarterly revenue pivot by store, rolling 3 month revenue average (CTE + window function), and store revenue contribution percentage.

**Power BI Dashboard** (7 pages)

| Page | Visuals |
|---|---|
| Executive Summary | Revenue KPI cards, YoY comparison, profit margin gauge |
| Revenue Trends | Monthly line chart, seasonal annotations, Q4 highlight |
| Store Performance | Ranked bar chart, map visual, store comparison table |
| Product Analysis | Category donut, top 10 products table, margin heatmap |
| Customer Segments | Age group revenue bars, member vs non member split |
| Discount Analysis | Discount tier impact on margin, transaction volume |
| YoY Growth | Store level growth waterfall chart |

---

### Project Structure

```
retail-analytics/
  src/
    data_generator.py       Generates realistic 3 year retail dataset
    etl.py                  ETL pipeline — clean, transform, load
  sql/
    analysis.sql            12 SQL queries (CTEs, window functions, JOINs)
  data/
    transactions.csv        60,763 transaction records
    stores.csv              7 store locations
    products.csv            16 products across 5 categories
    customers.csv           2,000 customer profiles
    processed/              ETL output tables for Power BI
  powerbi/
    retail_dashboard.pbix   Power BI dashboard file
  sample_output/            Dashboard screenshots
  insights_report.md        Written analysis and recommendations
```

---

### Setup

```
git clone https://github.com/NadiLin8/retail-analytics.git
cd retail-analytics
pip install -r requirements.txt

python src/data_generator.py
python src/etl.py
```

Open `powerbi/retail_dashboard.pbix` in Power BI Desktop and refresh the data source to point to `data/processed/`.

---

### Context

This project reflects the operational questions I work with as a Retail Manager at Claire's — which locations outperform, how seasonal demand shifts inventory needs, where discounting erodes margin, and how customer segments drive different buying patterns. The difference is scale: this pipeline processes 60,000+ transactions systematically, surfacing the same patterns I track on the floor but across years and regions.
