"""
data_generator.py - Canadian Retail Sales Data Generator
=========================================================
Generates a realistic 3-year retail sales dataset modelled
after a multi-location Canadian accessories/wellness retailer.

Seneca CPA skills demonstrated:
- OOP with classes (OOP in C++)
- NumPy distributions for realistic data (DSA / data analysis)
- Pandas for structured output (Database Systems)
- Modular design (Software Analysis & Design)
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta


class RetailDataGenerator:
    """
    Generates synthetic but realistic Canadian retail sales data.
    Models seasonal trends, location performance, and product categories.
    """

    STORES = [
        {"store_id": "S001", "store_name": "Eaton Centre",     "city": "Toronto",   "province": "ON", "store_type": "Mall"},
        {"store_id": "S002", "store_name": "Yorkdale",         "city": "Toronto",   "province": "ON", "store_type": "Mall"},
        {"store_id": "S003", "store_name": "Scarborough Town", "city": "Toronto",   "province": "ON", "store_type": "Mall"},
        {"store_id": "S004", "store_name": "Square One",       "city": "Mississauga","province": "ON","store_type": "Mall"},
        {"store_id": "S005", "store_name": "Rideau Centre",    "city": "Ottawa",    "province": "ON", "store_type": "Mall"},
        {"store_id": "S006", "store_name": "Metrotown",        "city": "Burnaby",   "province": "BC", "store_type": "Mall"},
        {"store_id": "S007", "store_name": "Chinook Centre",   "city": "Calgary",   "province": "AB", "store_type": "Mall"},
    ]

    PRODUCTS = [
        # (product_id, name, category, cost, base_price)
        ("P001", "Silver Stud Earrings",     "Jewellery",    3.50,  12.99),
        ("P002", "Gold Hoop Earrings",       "Jewellery",    5.00,  18.99),
        ("P003", "Crystal Necklace",         "Jewellery",    6.00,  22.99),
        ("P004", "Charm Bracelet",           "Jewellery",    7.50,  24.99),
        ("P005", "Hair Clips Set",           "Hair",         2.00,   8.99),
        ("P006", "Scrunchie Pack",           "Hair",         1.50,   6.99),
        ("P007", "Headband",                 "Hair",         2.50,   9.99),
        ("P008", "Glitter Nail Polish",      "Beauty",       1.80,   7.99),
        ("P009", "Lip Gloss Set",            "Beauty",       3.00,  11.99),
        ("P010", "Skincare Starter Kit",     "Beauty",       8.00,  29.99),
        ("P011", "Phone Case",               "Accessories",  3.50,  14.99),
        ("P012", "Tote Bag",                 "Accessories",  6.00,  19.99),
        ("P013", "Sunglasses",               "Accessories",  5.00,  17.99),
        ("P014", "Vitamin C Supplements",    "Wellness",     6.00,  24.99),
        ("P015", "Protein Powder",           "Wellness",    12.00,  39.99),
        ("P016", "Collagen Gummies",         "Wellness",     7.00,  27.99),
    ]

    PAYMENT_METHODS = ["Credit Card", "Debit Card", "Cash", "Gift Card"]
    PAYMENT_WEIGHTS = [0.45, 0.35, 0.12, 0.08]

    def __init__(self, start_date: str = "2022-01-01",
                 end_date: str = "2024-12-31",
                 transactions_per_day: int = 45,
                 output_dir: str = "data",
                 seed: int = 42):
        self.start_date = datetime.strptime(start_date, "%Y-%m-%d")
        self.end_date   = datetime.strptime(end_date, "%Y-%m-%d")
        self.tpd        = transactions_per_day
        self.output_dir = output_dir
        self.rng        = np.random.default_rng(seed)
        os.makedirs(output_dir, exist_ok=True)

    # ── Public interface ───────────────────────────────────────────────

    def generate_all(self) -> dict[str, pd.DataFrame]:
        """Generate all tables and save to CSV."""
        print("Generating retail sales dataset...")

        tables = {
            "stores":       self._stores_table(),
            "products":     self._products_table(),
            "customers":    self._customers_table(n=2000),
            "transactions": self._transactions_table(),
        }

        for name, df in tables.items():
            path = os.path.join(self.output_dir, f"{name}.csv")
            df.to_csv(path, index=False)
            print(f"  {name}.csv — {len(df):,} rows")

        print(f"\nAll files saved to '{self.output_dir}/'")
        return tables

    # ── Table generators ───────────────────────────────────────────────

    def _stores_table(self) -> pd.DataFrame:
        return pd.DataFrame(self.STORES)

    def _products_table(self) -> pd.DataFrame:
        rows = []
        for pid, name, cat, cost, price in self.PRODUCTS:
            rows.append({
                "product_id":   pid,
                "product_name": name,
                "category":     cat,
                "unit_cost":    cost,
                "unit_price":   price,
                "margin_pct":   round((price - cost) / price * 100, 1),
            })
        return pd.DataFrame(rows)

    def _customers_table(self, n: int) -> pd.DataFrame:
        provinces = ["ON", "BC", "AB", "QC", "MB"]
        age_groups = ["13-17", "18-24", "25-34", "35-44", "45+"]
        return pd.DataFrame({
            "customer_id":  [f"C{str(i).zfill(5)}" for i in range(1, n+1)],
            "age_group":    self.rng.choice(age_groups, size=n, p=[0.20, 0.35, 0.25, 0.12, 0.08]),
            "province":     self.rng.choice(provinces, size=n,  p=[0.55, 0.20, 0.15, 0.07, 0.03]),
            "member":       self.rng.choice([True, False], size=n, p=[0.60, 0.40]),
        })

    def _transactions_table(self) -> pd.DataFrame:
        """
        Generate daily transactions across all stores with:
        - Seasonal multipliers (holiday spikes, summer lulls)
        - Weekend uplift
        - Store-level performance variation
        - Realistic discount patterns
        """
        rows = []
        txn_id = 1
        current = self.start_date

        store_ids    = [s["store_id"] for s in self.STORES]
        product_ids  = [p[0] for p in self.PRODUCTS]
        product_map  = {p[0]: p for p in self.PRODUCTS}
        store_mult   = {"S001": 1.4, "S002": 1.3, "S003": 0.9,
                        "S004": 1.1, "S005": 0.95,"S006": 1.2, "S007": 1.0}

        while current <= self.end_date:
            month       = current.month
            day_of_week = current.weekday()  # 0=Mon, 6=Sun

            # Seasonal multiplier
            seasonal = {12: 2.2, 11: 1.6, 10: 1.1, 9: 1.0,
                        8: 0.9, 7: 0.85, 6: 0.9, 5: 1.0,
                        4: 1.1, 3: 1.0, 2: 0.95, 1: 0.8}.get(month, 1.0)
            weekend   = 1.35 if day_of_week >= 5 else 1.0
            n_txns    = max(1, int(self.rng.poisson(self.tpd * seasonal * weekend)))

            for _ in range(n_txns):
                store_id   = self.rng.choice(store_ids)
                product_id = self.rng.choice(product_ids)
                pid, pname, cat, cost, price = product_map[product_id]

                qty        = int(self.rng.choice([1,2,3,4], p=[0.65,0.22,0.09,0.04]))
                discount   = round(self.rng.choice([0, 0.10, 0.20, 0.30],
                                                    p=[0.60, 0.20, 0.15, 0.05]), 2)
                unit_sale  = round(price * (1 - discount) * store_mult[store_id], 2)
                revenue    = round(unit_sale * qty, 2)
                cogs       = round(cost * qty, 2)
                profit     = round(revenue - cogs, 2)

                rows.append({
                    "transaction_id":  f"T{str(txn_id).zfill(7)}",
                    "date":            current.strftime("%Y-%m-%d"),
                    "year":            current.year,
                    "month":           current.month,
                    "month_name":      current.strftime("%B"),
                    "quarter":         f"Q{(current.month - 1) // 3 + 1}",
                    "day_of_week":     current.strftime("%A"),
                    "is_weekend":      day_of_week >= 5,
                    "store_id":        store_id,
                    "product_id":      product_id,
                    "customer_id":     f"C{str(self.rng.integers(1, 2001)).zfill(5)}",
                    "quantity":        qty,
                    "unit_price":      price,
                    "unit_sale_price": unit_sale,
                    "discount_pct":    discount * 100,
                    "revenue":         revenue,
                    "cogs":            cogs,
                    "gross_profit":    profit,
                    "payment_method":  self.rng.choice(
                                         self.PAYMENT_METHODS,
                                         p=self.PAYMENT_WEIGHTS),
                })
                txn_id += 1

            current += timedelta(days=1)

        return pd.DataFrame(rows)


if __name__ == "__main__":
    gen = RetailDataGenerator()
    gen.generate_all()
