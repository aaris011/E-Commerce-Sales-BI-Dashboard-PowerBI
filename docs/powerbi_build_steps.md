# Power BI Build Steps

How I built this dashboard, step by step, so anyone can rebuild it.

## 1. Get the data
- Download **Online Retail II** from the UCI Machine Learning Repository (two Excel sheets: 2009–2010 and 2010–2011).
- Quick start instead: use `data/cleaned_sales_sample_100k.csv` from this repo (100k cleaned rows; totals will be smaller than the full-data KPIs in the README).

## 2. Power Query cleaning
1. Append both yearly sheets into one table named `Sales`.
2. Set types: Invoice (Text), InvoiceDate (Date/Time), Quantity (Whole Number), Price (Decimal Number), Customer ID (Whole Number).
3. Filter out rows where Price ≤ 0 (free/adjustment lines distort revenue).
4. Add custom column `IsCancellation` = `Text.StartsWith([Invoice], "C")`.
5. Add custom column `Revenue` = `[Quantity] * [Price]`.
6. Trim Description and Country text; replace missing Customer ID with blank (keep the row — it is still real revenue).

## 3. DAX measures
Create the measures from `powerbi/DAX_measures.dax` on the Sales table:
Total Revenue, Total Orders, Total Customers, Avg Order Value, Units Sold, Revenue MoM %, Cancellation Rate %, Top Customer Revenue.

Tip from my own mistake: use measures, not calculated columns, for KPIs — measures respond to slicers, columns don't.

## 4. Visuals
- KPI cards (top row): Total Revenue, Total Orders, Total Customers, Avg Order Value, Cancellation Rate %.
- Line chart: Revenue by month (shows Nov–Dec seasonality).
- Bar chart: Revenue by Country (UK dominates — consider a log scale or "Top 10 + Other").
- Bar chart: Top 10 products by Revenue (exclude StockCode M/POST first).
- Column chart: Cancelled invoices by month.
- Slicers: Country, InvoiceDate (date range).

## 5. Check your numbers
Compare against `data/key_metrics.json` (full dataset): revenue £20,972,594.57, orders 40,077, customers 5,878, cancellation rate 17.14%. If your revenue is higher, you probably included cancellations or manual entries.
