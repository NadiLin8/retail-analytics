# Canadian Retail Sales Analytics — Insights Report

**Author:** Nadi Aung Lin  
**Dataset:** 60,763 transactions · 7 stores · 3 years (2022–2024)  
**Tools:** Python (pandas, NumPy) · SQL (SQLite) · Power BI

---

## Executive Summary

Analysis of 3 years of retail sales data across 7 Canadian locations reveals a stable, profitable business generating **$1.82M in total revenue** with a **74.6% gross profit margin**. While overall revenue is consistent year-over-year, significant performance gaps exist between store locations and product categories — presenting clear opportunities for optimization.

---

## Key Findings

### 1. Revenue is Stable but Flat

| Year | Revenue | Transactions | AOV |
|---|---|---|---|
| 2022 | $609,400 | 20,279 | $30.05 |
| 2023 | $607,185 | 20,248 | $29.99 |
| 2024 | $607,967 | 20,236 | $30.04 |

**Insight:** Revenue has plateaued with less than 0.1% growth year-over-year. The business is stable but not growing. Average order value ($30) has remained unchanged — indicating no successful upselling strategy has been implemented.

**Recommendation:** Introduce bundle promotions (e.g. "Buy 2 Jewellery items, get a Hair accessory 20% off") to increase AOV without requiring more traffic.

---

### 2. Toronto Locations Outperform Significantly

| Store | City | Revenue | Margin |
|---|---|---|---|
| Eaton Centre | Toronto | $330,115 | 79.7% |
| Yorkdale | Toronto | $299,842 | 78.1% |
| Metrotown | Burnaby | $281,650 | 76.2% |
| Square One | Mississauga | $256,769 | 74.1% |
| Chinook Centre | Calgary | $227,708 | 71.6% |
| Rideau Centre | Ottawa | $221,249 | 70.1% |
| Scarborough Town | Toronto | $207,219 | 68.3% |

**Insight:** Eaton Centre generates **59% more revenue** than Scarborough Town despite both being Toronto locations. High-foot-traffic premium malls (Eaton Centre, Yorkdale) drive both higher revenue and higher margins.

**Recommendation:** Review Scarborough Town's product mix — it may be over-indexed on lower-margin categories. Consider piloting Eaton Centre's top-selling SKUs there first.

---

### 3. Wellness is the Top Revenue Category

| Category | Revenue | Margin |
|---|---|---|
| Wellness | $559,098 | 74.3% |
| Jewellery | $482,412 | 73.8% |
| Accessories | $324,686 | 73.9% |
| Beauty | $305,114 | 75.5% |
| Hair | $153,241 | 77.9% |

**Insight:** Wellness leads revenue but Hair has the **highest margin (77.9%)** despite lowest revenue. This suggests Hair products are undermarketed relative to their profitability.

**Recommendation:** Increase Hair category floor space and promotional visibility. Even a 20% revenue lift in Hair would add ~$30K annually at minimal cost increase.

---

### 4. Q4 (Holiday Season) Drives Disproportionate Revenue

Seasonal multiplier analysis shows December transactions run at **2.2x the baseline rate**, with November at 1.6x. Q4 alone accounts for approximately **35% of annual revenue**.

**Insight:** The business is heavily holiday-dependent. A poor Q4 could significantly impact annual performance.

**Recommendation:** Ensure adequate stock levels by October and begin pre-holiday marketing campaigns in late October rather than November.

---

### 5. Weekday Traffic is Underutilized

| Day Type | Transactions | AOV |
|---|---|---|
| Weekday | 39,390 | $30.11 |
| Weekend | 21,373 | $29.87 |

**Insight:** Weekdays generate 64% of transactions but customers spend slightly more per visit. Weekend campaigns may be over-resourced relative to their AOV contribution.

**Recommendation:** Consider weekday loyalty promotions ("Double Points Tuesday") to maintain weekday traffic volume and increase AOV.

---

### 6. Discounting is Frequent but Measured

60% of transactions occur at full price, with 20% at 10% off and 15% at 20% off. Discounted transactions show lower profit margins but maintain positive contribution.

**Recommendation:** Monitor discount frequency by store — if Scarborough Town is discounting more heavily to drive traffic, this explains its lower margin and may indicate a positioning issue rather than a product mix issue.

---

## Dashboard KPIs (Power BI)

The accompanying Power BI dashboard tracks:

- **Total Revenue** — with YoY comparison card
- **Gross Profit Margin %** — target line at 74%
- **Avg Order Value** — trend over time
- **Revenue by Store** — ranked bar chart
- **Monthly Revenue Trend** — line chart with seasonal annotations
- **Category Revenue Split** — donut chart
- **Top 10 Products** — table with margin column

---

## Data Notes

- Dataset is synthetically generated to mirror realistic Canadian retail patterns
- Seasonal multipliers based on published Canadian retail seasonality data
- Store performance multipliers reflect typical mall tier differences (flagship vs community)
- All prices in CAD
