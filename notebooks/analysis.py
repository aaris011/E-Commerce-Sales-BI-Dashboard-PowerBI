"""
E-Commerce Sales & BI Dashboard — KPI verification script
Author: MD Aaris

I built the dashboard in Power BI, but I don't trust a number until I've
recomputed it a second way. This script uses Pandas to reproduce every KPI
in the README from the raw UCI Online Retail II dataset.

Usage:
    python notebooks/analysis.py [path_to_online_retail_II.xlsx]

If no path is given, it falls back to the 100k cleaned sample in data/
(numbers will be smaller than the full-dataset KPIs).
"""

import json
import sys
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent


def load_raw(path: str) -> pd.DataFrame:
    """The UCI file has two sheets (one per year) — append them."""
    sheets = pd.read_excel(path, sheet_name=None)
    df = pd.concat(sheets.values(), ignore_index=True)
    print(f"Raw rows: {len(df):,}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Same cleaning as my Power Query steps, so both tools agree."""
    df = df.copy()
    df["Invoice"] = df["Invoice"].astype(str)
    # Cancellations are invoices starting with 'C'. I flag them instead of
    # deleting them because cancellation rate is itself a KPI.
    df["IsCancellation"] = df["Invoice"].str.startswith("C")
    # Zero/negative prices are adjustments, not sales.
    df = df[df["Price"] > 0]
    df["Revenue"] = df["Quantity"] * df["Price"]
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    print(f"Clean rows: {len(df):,}")
    return df


def kpis(df: pd.DataFrame) -> dict:
    sales = df[~df["IsCancellation"]]
    cancels = df[df["IsCancellation"]]
    revenue = sales["Revenue"].sum()
    orders = sales["Invoice"].nunique()
    return {
        "revenue_gbp": round(revenue, 2),
        "orders": int(orders),
        "customers": int(sales["Customer ID"].nunique()),
        "countries": int(sales["Country"].nunique()),
        "products": int(sales["StockCode"].nunique()),
        "avg_order_value_gbp": round(revenue / orders, 2),
        "cancellation_invoices": int(cancels["Invoice"].nunique()),
        # 17.14% — the number that surprised me most in this project.
        "cancellation_rate_pct": round(
            100 * cancels["Invoice"].nunique() / df["Invoice"].nunique(), 2
        ),
        "cancelled_value_gbp": round(-cancels["Revenue"].sum(), 2),
    }


def main() -> None:
    if len(sys.argv) > 1:
        df = clean(load_raw(sys.argv[1]))
    else:
        sample = REPO / "data" / "cleaned_sales_sample_100k.csv"
        print(f"No raw file given — using sample: {sample}")
        df = pd.read_csv(sample, parse_dates=["InvoiceDate"])

    result = kpis(df)
    print(json.dumps(result, indent=2))

    # A couple of quick sanity checks I ran while building:
    sales = df[~df["IsCancellation"]]
    top_country = sales.groupby("Country")["Revenue"].sum().idxmax()
    print(f"Top country by revenue: {top_country}")  # United Kingdom, ~85%
    monthly = sales.groupby(sales["InvoiceDate"].dt.to_period("M"))["Revenue"].sum()
    print(f"Best month: {monthly.idxmax()} (£{monthly.max():,.0f})")  # Nov/Dec peak


if __name__ == "__main__":
    main()
