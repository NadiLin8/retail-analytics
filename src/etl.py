"""
etl.py - Retail Sales ETL & Analysis Pipeline
===============================================
Seneca CPA skills demonstrated:
- Pandas data cleaning and transformation (Database Systems)
- Aggregation and GROUP BY logic (Advanced SQL / DSA)
- Derived KPI calculations (Software Analysis & Design)
- File I/O and modular design (UNIX Systems Programming)
- OOP encapsulation (OOP in C++)
"""

import pandas as pd
import numpy as np
import os
import glob


class RetailETL:
    """
    Extracts, transforms, and loads retail sales data.
    Produces clean analytical tables ready for Power BI or SQL.
    """

    def __init__(self, data_dir: str = "data", output_dir: str = "data/processed"):
        self.data_dir   = data_dir
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    # ── Public interface ───────────────────────────────────────────────

    def run(self) -> dict[str, pd.DataFrame]:
        """Full ETL pipeline — extract → clean → transform → load."""
        print("Running ETL pipeline...")

        raw    = self._extract()
        clean  = self._clean(raw)
        tables = self._transform(clean)
        self._load(tables)
        self._print_summary(tables)
        return tables

    # ── Extract ────────────────────────────────────────────────────────

    def _extract(self) -> dict[str, pd.DataFrame]:
        print("\n[1/3] Extracting raw data...")
        tables = {}
        for path in glob.glob(os.path.join(self.data_dir, "*.csv")):
            name = os.path.splitext(os.path.basename(path))[0]
            if name != "processed":
                tables[name] = pd.read_csv(path)
                print(f"  Loaded {name}.csv — {len(tables[name]):,} rows")
        return tables

    # ── Clean ──────────────────────────────────────────────────────────

    def _clean(self, raw: dict) -> dict[str, pd.DataFrame]:
        print("\n[2/3] Cleaning data...")
        txn = raw["transactions"].copy()

        before = len(txn)
        txn = txn.drop_duplicates()
        txn = txn.dropna(subset=["transaction_id", "date", "store_id",
                                  "product_id", "revenue"])
        txn["date"]     = pd.to_datetime(txn["date"])
        txn["revenue"]  = pd.to_numeric(txn["revenue"],  errors="coerce")
        txn["quantity"] = pd.to_numeric(txn["quantity"], errors="coerce")
        txn = txn[txn["revenue"] > 0]
        txn = txn[txn["quantity"] > 0]

        print(f"  Transactions: {before:,} → {len(txn):,} (removed {before - len(txn):,} invalid rows)")
        raw["transactions"] = txn
        return raw

    # ── Transform ──────────────────────────────────────────────────────

    def _transform(self, clean: dict) -> dict[str, pd.DataFrame]:
        print("\n[3/3] Transforming into analytical tables...")
        txn      = clean["transactions"]
        stores   = clean["stores"]
        products = clean["products"]

        # Enrich transactions with store and product info
        txn = txn.merge(stores[["store_id", "store_name", "city", "province"]],
                        on="store_id", how="left")
        txn = txn.merge(products[["product_id", "product_name", "category", "margin_pct"]],
                        on="product_id", how="left")

        return {
            "fact_transactions":     txn,
            "kpi_monthly_revenue":   self._monthly_revenue(txn),
            "kpi_store_performance": self._store_performance(txn),
            "kpi_product_analysis":  self._product_analysis(txn),
            "kpi_category_trends":   self._category_trends(txn),
            "kpi_customer_segments": self._customer_segments(txn, clean["customers"]),
            "kpi_yoy_growth":        self._yoy_growth(txn),
        }

    def _monthly_revenue(self, txn: pd.DataFrame) -> pd.DataFrame:
        """Monthly revenue, profit, transactions and AOV."""
        monthly = (
            txn.groupby(["year", "month", "month_name", "quarter"])
            .agg(
                total_revenue=("revenue",      "sum"),
                total_profit=("gross_profit",  "sum"),
                total_transactions=("transaction_id", "count"),
                total_units=("quantity",       "sum"),
            )
            .reset_index()
            .sort_values(["year", "month"])
        )
        monthly["aov"]          = (monthly["total_revenue"] / monthly["total_transactions"]).round(2)
        monthly["profit_margin"] = (monthly["total_profit"]  / monthly["total_revenue"] * 100).round(1)
        monthly["total_revenue"] = monthly["total_revenue"].round(2)
        monthly["total_profit"]  = monthly["total_profit"].round(2)
        return monthly

    def _store_performance(self, txn: pd.DataFrame) -> pd.DataFrame:
        """Store-level KPIs with revenue rank."""
        stores = (
            txn.groupby(["store_id", "store_name", "city", "province"])
            .agg(
                total_revenue=("revenue",        "sum"),
                total_profit=("gross_profit",    "sum"),
                total_transactions=("transaction_id", "count"),
                avg_discount=("discount_pct",    "mean"),
            )
            .reset_index()
            .sort_values("total_revenue", ascending=False)
        )
        stores["revenue_rank"]   = range(1, len(stores) + 1)
        stores["profit_margin"]  = (stores["total_profit"] / stores["total_revenue"] * 100).round(1)
        stores["avg_discount"]   = stores["avg_discount"].round(1)
        stores["total_revenue"]  = stores["total_revenue"].round(2)
        stores["total_profit"]   = stores["total_profit"].round(2)
        return stores

    def _product_analysis(self, txn: pd.DataFrame) -> pd.DataFrame:
        """Product-level revenue, units sold, and margin."""
        products = (
            txn.groupby(["product_id", "product_name", "category"])
            .agg(
                total_revenue=("revenue",        "sum"),
                total_units=("quantity",         "sum"),
                total_profit=("gross_profit",    "sum"),
                avg_discount=("discount_pct",    "mean"),
            )
            .reset_index()
            .sort_values("total_revenue", ascending=False)
        )
        products["profit_margin"] = (products["total_profit"] / products["total_revenue"] * 100).round(1)
        products["revenue_rank"]  = range(1, len(products) + 1)
        products["total_revenue"] = products["total_revenue"].round(2)
        return products

    def _category_trends(self, txn: pd.DataFrame) -> pd.DataFrame:
        """Category revenue by year and quarter."""
        return (
            txn.groupby(["year", "quarter", "category"])
            .agg(
                total_revenue=("revenue",     "sum"),
                total_units=("quantity",      "sum"),
                total_profit=("gross_profit", "sum"),
            )
            .reset_index()
            .sort_values(["year", "quarter", "total_revenue"], ascending=[True, True, False])
            .round(2)
        )

    def _customer_segments(self, txn: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
        """Revenue by customer age group and membership status."""
        merged = txn.merge(customers[["customer_id", "age_group", "member"]],
                           on="customer_id", how="left")
        return (
            merged.groupby(["age_group", "member"])
            .agg(
                total_revenue=("revenue",        "sum"),
                total_transactions=("transaction_id", "count"),
                avg_order_value=("revenue",      "mean"),
            )
            .reset_index()
            .round(2)
        )

    def _yoy_growth(self, txn: pd.DataFrame) -> pd.DataFrame:
        """Year-over-year revenue growth by store."""
        yearly = (
            txn.groupby(["store_id", "store_name", "year"])
            .agg(total_revenue=("revenue", "sum"))
            .reset_index()
        )
        yearly = yearly.sort_values(["store_id", "year"])
        yearly["prev_revenue"] = yearly.groupby("store_id")["total_revenue"].shift(1)
        yearly["yoy_growth_pct"] = (
            (yearly["total_revenue"] - yearly["prev_revenue"])
            / yearly["prev_revenue"] * 100
        ).round(1)
        return yearly.round(2)

    # ── Load ───────────────────────────────────────────────────────────

    def _load(self, tables: dict) -> None:
        for name, df in tables.items():
            path = os.path.join(self.output_dir, f"{name}.csv")
            df.to_csv(path, index=False)

    def _print_summary(self, tables: dict) -> None:
        txn  = tables["fact_transactions"]
        perf = tables["kpi_store_performance"]

        print("\n" + "="*55)
        print("     RETAIL ANALYTICS — ETL SUMMARY")
        print("="*55)
        print(f"  Date range          : {txn['date'].min().date()} → {txn['date'].max().date()}")
        print(f"  Total transactions  : {len(txn):,}")
        print(f"  Total revenue       : ${txn['revenue'].sum():,.2f}")
        print(f"  Total gross profit  : ${txn['gross_profit'].sum():,.2f}")
        print(f"  Profit margin       : {txn['gross_profit'].sum()/txn['revenue'].sum()*100:.1f}%")
        print(f"  Avg order value     : ${txn['revenue'].mean():.2f}")
        print(f"  Top store           : {perf.iloc[0]['store_name']} (${perf.iloc[0]['total_revenue']:,.2f})")
        print(f"  Processed tables    : {len(tables)}")
        print("="*55)
        print(f"\nProcessed CSVs saved to 'data/processed/'")


if __name__ == "__main__":
    etl = RetailETL()
    etl.run()
