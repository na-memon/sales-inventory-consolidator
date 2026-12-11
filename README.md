# Multi-File Sales & Inventory Consolidator (Python + Excel Power Query + VBA Dashboard)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-orange)
![Excel](https://img.shields.io/badge/Excel-Dashboard-green)
![Power Query](https://img.shields.io/badge/Power%20Query-ETL-yellow)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

An end-to-end e-commerce and retail reporting automation pipeline that merges messy multi-channel sales exports (**Shopify** and **Amazon**), removes duplicate orders, reconciles stock against an inventory master file, flags low-stock SKUs, and builds an interactive Excel dashboard with one-click refresh.

---
## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Key Features
- **Automated Data Cleaning (`Python/consolidate.py`)**: Standardizes inconsistent headers, trims whitespace, normalizes SKUs to uppercase, parses currency strings (`$`), and removes duplicate orders across channels.
- **Inventory & Reorder Intelligence**: Joins cleaned sales against `inventory_master.csv` to calculate `Units_Sold`, `Remaining_Stock`, and `LOW STOCK - REORDER` alerts with conditional red highlighting.
- **No-Code Power Query Pipeline (`power_query/sales_inventory_power_query.m`)**: Refreshes multi-channel CSVs directly inside Excel via **Data -> Refresh All**.
- **Interactive VBA Dashboard (`Excel/SalesInventoryDashboard.xlsm`)**: Generates KPI summary cards (**Total Revenue**, **Units Sold**, **Need Reorder**, **Stock OK**), an inline **Reorder Status** slicer, clustered column charts, and a **Refresh & Update** button.

---

## Project Structure
```text
sales-inventory-consolidator/
├── Excel/
│   ├── SalesInventoryDashboard.xlsm
│   
├── output/
│   └── Consolidated_Sales_Inventory_Report.xlsx
├── power_query/
│   └── sales_inventory_power_query.m
├── Python/
│   ├── consolidate.py
│   └── generate_sample_data.py
├── raw_exports/
│   ├── shopify_sales.csv
│   ├── amazon_sales.csv
│   └── inventory_master.csv
├── .gitignore
├── README.md
└── requirements.txt
```

## Automation Workflow
```
Amazon CSV ──┐
             ├──> Python / Power Query Cleaning & Deduplication
Shopify CSV ─┘
                       │
                       ▼
          Inventory Master Reconciliation
                       │
                       ▼
    Interactive Excel Dashboard (KPIs, Charts & Slicer)
```

## Quick Start
1. Python Batch Report (Python/consolidate.py)
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python Python/consolidate.py

This outputs output/Consolidated_Sales_Inventory_Report.xlsx with three tabs: Executive_Summary, Inventory_Status, and All_Cleaned_Sales.

2. Excel Power Query + VBA Dashboard (Excel/SalesInventoryDashboard.xlsm)
Drop updated sales or stock CSVs into raw_exports/.

Open Excel/SalesInventoryDashboard.xlsm and click Enable Content.

Click Refresh & Update on the Dashboard tab (or run CreateDashboard via Alt + F8) to refresh Power Query tables, KPI cards, charts, and the inline status slicer.


## Dashboard Preview

![Dashboard](image.png)


Author
Dr. Najeeb Akhter
