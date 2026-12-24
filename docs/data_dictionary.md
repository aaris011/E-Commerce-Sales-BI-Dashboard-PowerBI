# Data Dictionary

Dataset: UCI Online Retail II — transactions of a UK-based online retailer, 01 Dec 2009 to 09 Dec 2011. Raw rows: 1,067,371. After cleaning: 1,061,164 rows (1,041,670 sales + 19,494 cancellation rows).

## Columns (cleaned_sales_sample_100k.csv)

| Column | Type | Description |
|---|---|---|
| Invoice | Text | Invoice number. Cancellation invoices start with "C" (e.g. C489449). |
| StockCode | Text | Product code. Special codes: M = Manual entry, POST = postage — excluded from product rankings. |
| Description | Text | Product name. |
| Quantity | Whole number | Units in this line. Negative on cancellation lines. |
| InvoiceDate | Date/Time | When the invoice was generated. |
| Price | Decimal (£) | Unit price. Rows with price ≤ 0 were removed during cleaning. |
| Customer ID | Whole number | Customer identifier. Missing for some guest transactions — these count in revenue but not in customer KPIs. |
| Country | Text | Customer country (43 countries; UK ≈ 85% of revenue). |
| Revenue | Decimal (£) | Calculated: Quantity × Price. |
| IsCancellation | True/False | True when Invoice starts with "C". Kept as a flag (not deleted) so cancellation rate can be measured. |

## Aggregate files in data/

| File | Grain | Contents |
|---|---|---|
| monthly_trend.csv | YearMonth | Revenue, Orders, Customers, Units per month (sales only). |
| revenue_by_country.csv | Country | Revenue, Orders, Customers per country. |
| top_products.csv | StockCode | Revenue, Units, Orders per product (manual/postage codes excluded in README ranking). |
| top_customers.csv | Customer ID | Top 100 customers by revenue, with order count and last purchase date. |
| cancellations_monthly.csv | YearMonth | Cancelled invoice count and cancelled value per month. |
| key_metrics.json | — | Headline KPIs computed from the full dataset. |

## KPI definitions

- **Total Revenue** = Σ(Quantity × Price) over sales lines (cancellations excluded).
- **Orders** = distinct sales Invoice count (40,077).
- **Customers** = distinct Customer ID count (5,878).
- **Avg Order Value** = Total Revenue / Orders (£523.31).
- **Cancellation Rate %** = cancellation invoices / all invoices (8,292 / 48,369 = 17.14%).
