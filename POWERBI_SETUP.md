# Power BI Dashboard Setup Guide

## Step 1 — Install Power BI Desktop
Download free from: https://powerbi.microsoft.com/desktop

## Step 2 — Run the Python pipeline first
```bash
python src/data_generator.py
python src/etl.py
```
This creates all CSV files in `data/processed/`

## Step 3 — Connect Power BI to your data

1. Open Power BI Desktop
2. Click **Get Data** → **Text/CSV**
3. Load these files from `data/processed/`:
   - `fact_transactions.csv`
   - `kpi_monthly_revenue.csv`
   - `kpi_store_performance.csv`
   - `kpi_product_analysis.csv`
   - `kpi_category_trends.csv`
   - `kpi_yoy_growth.csv`

## Step 4 — Build these visuals

### Page 1: Executive Summary
- **4 KPI Cards:** Total Revenue | Gross Profit | Avg Order Value | Total Transactions
- **Bar Chart:** Revenue by Store (from kpi_store_performance)
- **Donut Chart:** Revenue by Category (from kpi_product_analysis)

### Page 2: Revenue Trends
- **Line Chart:** Monthly Revenue over time (from kpi_monthly_revenue)
  - X-axis: date (year + month)
  - Y-axis: total_revenue
  - Add a second line for total_profit
- **Column Chart:** Revenue by Quarter

### Page 3: Store Performance
- **Clustered Bar Chart:** Store revenue ranked
- **Table:** Store name | Revenue | Profit Margin % | Avg Discount %
- **KPI Card:** Top performing store

### Page 4: Product Analysis
- **Bar Chart:** Top 10 products by revenue
- **Scatter Plot:** Revenue vs Profit Margin by category
- **Table:** Product name | Units sold | Revenue | Margin %

### Page 5: YoY Growth
- **Line Chart:** Annual revenue per store (from kpi_yoy_growth)
- **Column Chart:** YoY growth % by store

## Step 5 — Add slicers (filters)
- Year slicer
- Store slicer
- Category slicer

## Step 6 — Formatting tips
- Use a consistent color theme (blues/greens work well)
- Add your name and date to the report footer
- Set all currency fields to CAD format

## Step 7 — Export screenshots
- File → Export → Export to PDF
- Take screenshots of each page for your GitHub README and LinkedIn

## Step 8 — Add to GitHub
Save your `.pbix` file to the `powerbi/` folder and push to GitHub.
Note: `.pbix` files are binary but GitHub will store them — viewers can download and open in Power BI Desktop.
