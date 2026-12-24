# E-Commerce Sales & Business Intelligence Dashboard (Power BI)

Hi, I'm **MD Aaris**, a B.E. Computer Science Engineering student at Chandigarh University (2024–2028). I'm learning data analytics by building projects on real datasets, and this is the project where I properly understood how business intelligence works end to end — not just making charts, but cleaning messy data, defining KPIs, and answering business questions.

![Dashboard](screenshots/dashboard.png)

## Why I built this

In interviews and in my coursework, Power BI kept coming up, but most tutorials use tiny, already-clean tables. I wanted to work with data at a realistic scale, so I picked the **UCI Online Retail II** dataset — over **1 million transactions** (1,067,371 rows, Dec 2009 – Dec 2011) from a UK-based online retailer. My goal was simple: build a dashboard a sales manager could actually use to see revenue, orders, customers, top products and cancellations at a glance.

## What the dashboard shows

| KPI | Value |
|---|---|
| Total revenue | £20,972,594.57 |
| Orders | 40,077 |
| Customers | 5,878 |
| Countries | 43 |
| Products | 4,917 |
| Avg order value | £523.31 |
| Cancellation invoices | 8,292 (17.14% of invoices) |
| Cancelled value | £1,526,667.86 |

All numbers are computed directly from the dataset — the script in `notebooks/analysis.py` reproduces them.

## Insights I found

- **The UK dominates:** £17.87M (~85%) of revenue comes from the United Kingdom. EIRE, Netherlands, Germany and France follow far behind, so international growth is mostly untapped.
- **Seasonality is strong:** revenue peaks every Nov–Dec (Christmas wholesale demand) and dips Feb–Apr. Inventory and staffing should be planned around this.
- **Top product:** REGENCY CAKESTAND 3 TIER (£344,563), then WHITE HANGING HEART T-LIGHT HOLDER (£262,931).
- **Cancellations hurt:** 17.14% of invoices are cancellations worth £1.53M, spiking in December both years — exactly when the business can least afford it. This was the insight that surprised me most.
- **A few customers matter a lot:** the top customer alone spent £608,822 across 145 orders. Losing a handful of such customers would visibly hit revenue, so retention focus makes sense (`data/top_customers.csv`).

## Challenges I faced (and what I learned)

1. **Cancellations are hidden in plain sight.** Cancelled invoices have invoice numbers starting with "C" and negative quantities. If you just sum everything, revenue is wrong. I learned to flag them separately (`IsCancellation`) instead of deleting them, because cancellation rate itself is an important KPI.
2. **Dirty rows:** zero/negative prices, missing Customer IDs, and non-product codes like `M` (Manual) and postage. Manual entries alone were £340,716 — if I hadn't excluded them, my "top product" would have been a bookkeeping entry! Data cleaning is not a formality; it changes the answer.
3. **Scale:** 1M+ rows taught me why aggregations and a star-schema mindset matter in Power BI, and why DAX measures (not calculated columns) are the right tool for KPIs that must respond to slicers.
4. **DAX context:** writing `Revenue MoM %` with `DATEADD` finally made filter context click for me — the same measure gives different answers depending on the slicers, which is the whole point.

## How I built it

1. **Power Query:** merged both yearly sheets, fixed data types, removed non-positive prices, flagged cancellations, added `Revenue = Quantity × Price`. Steps are documented in [`docs/powerbi_build_steps.md`](docs/powerbi_build_steps.md).
2. **DAX measures:** Total Revenue, Total Orders, Total Customers, Avg Order Value, Revenue MoM %, Cancellation Rate % — see [`powerbi/DAX_measures.dax`](powerbi/DAX_measures.dax).
3. **Visuals:** KPI cards, monthly revenue trend, revenue by country, top products, monthly cancellations, with Country and Date slicers.
4. **Verification:** I cross-checked every KPI with a Python (Pandas) script so the dashboard numbers are not just "whatever Power BI showed".

## Repository structure

```
├── README.md
├── screenshots/dashboard.png      # dashboard image
├── data/                          # aggregates + 100k cleaned sample for Power BI
├── docs/
│   ├── data_dictionary.md         # every column explained
│   └── powerbi_build_steps.md     # step-by-step rebuild guide
├── notebooks/analysis.py          # commented Python script that reproduces all KPIs
├── powerbi/DAX_measures.dax       # DAX measures used in the report
└── documents/                     # project report PDF + Excel workbook
```

## How to run / rebuild

- **Python check:** `python notebooks/analysis.py` (needs pandas; point it at the raw UCI file or use the included sample).
- **Power BI:** follow [`docs/powerbi_build_steps.md`](docs/powerbi_build_steps.md) — import `data/cleaned_sales_sample_100k.csv`, create the DAX measures, build the visuals. Note: README KPIs come from the full 1,067,371 rows, so sample totals will be smaller.

## What I want to do next

- Add RFM customer segmentation and a repeat-purchase cohort view.
- Build a proper date dimension table and time-intelligence measures (YTD, rolling 3-month revenue).
- Publish the report to Power BI Service with row-level security by country.

## About me

I'm interested in Data Analyst, Business Intelligence and Risk/Fraud Analytics roles. Other projects: a retail banking fraud detection system (Python, Scikit-learn, 590,540 transactions) and SQL/Excel dashboard projects on my GitHub.

- Portfolio: https://md-aaris-portfolio.netlify.app/
- LinkedIn: https://www.linkedin.com/in/md-aaris-32b79432a/
- GitHub: https://github.com/aaris011

*Data source: UCI Machine Learning Repository — Online Retail II. This is a learning project on public data.*
