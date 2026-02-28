# 📌 Sales Data Analysis (SQL + Python + Power BI)

A data analytics project that extracts business insights from **52,000+ sales records** using SQL queries, Python-based exploratory analysis, and Power BI visualization.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-MySQL%20%7C%20PostgreSQL-orange?logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi&logoColor=white)
![Records](https://img.shields.io/badge/Records-52%2C000%2B-green)

---

## 🚀 Project Objective

Analyze large-scale sales data to uncover actionable patterns related to **revenue growth**, **product performance**, **customer segmentation**, and **regional trends** — delivering end-to-end analytics from raw data to interactive dashboards.

---

## 📂 Project Structure

```
analyst2/
├── data/
│   ├── generate_dataset.py      # Synthetic dataset generator (52K records)
│   └── sales_data.csv           # Generated dataset (after running generator)
├── sql/
│   └── sales_analysis.sql       # 12 advanced SQL query sections
├── python/
│   └── eda_analysis.py          # Full EDA with 12 visualizations
├── powerbi/
│   ├── prepare_powerbi_data.py  # Generates pre-aggregated CSVs for Power BI
│   ├── dashboard_guide.py       # Step-by-step dashboard build instructions
│   └── *.csv                    # Generated Power BI data files
├── visualizations/              # EDA chart outputs (.png)
├── requirements.txt
└── README.md
```

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Data** | Python (Pandas, NumPy) | Dataset generation & cleaning |
| **SQL** | MySQL / PostgreSQL | Data extraction & transformation |
| **Analysis** | Python (Matplotlib, Seaborn) | Exploratory Data Analysis |
| **Dashboard** | Power BI | Interactive visualization |

---

## 📊 Dataset Details

| Field | Description |
|-------|-------------|
| `Order_ID` | Unique transaction identifier |
| `Order_Date` | Transaction date (2022–2025) |
| `Customer_ID` | Customer identifier (~5,000 unique) |
| `Customer_Segment` | Consumer / Corporate / Home Office |
| `Region` | North / South / East / West / Central |
| `Product_Category` | 8 categories (Electronics, Clothing, etc.) |
| `Product_Name` | 80 unique products |
| `Quantity` | Units purchased (1–7) |
| `Unit_Price` | Price per unit |
| `Discount` | Applied discount (0–30%) |
| `Sales_Amount` | Total transaction value |
| `Profit` | Transaction profit |
| `Ship_Mode` | Standard / Second / First / Same Day |

---

## ⚡ Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate the Dataset

```bash
python data/generate_dataset.py
```

This creates `data/sales_data.csv` with 52,000 transaction records.

### 3. Run SQL Analysis

Import `data/sales_data.csv` into MySQL/PostgreSQL, then execute queries from:

```
sql/sales_analysis.sql
```

### 4. Run Python EDA

```bash
python python/eda_analysis.py
```

Generates 12 visualization charts in `visualizations/`.

### 5. Prepare Power BI Data

```bash
python powerbi/prepare_powerbi_data.py
```

Generates 10 pre-aggregated CSVs in `powerbi/` for dashboard import.

### 6. Build Power BI Dashboard

Follow the step-by-step instructions in `powerbi/dashboard_guide.py`.

---

## 🧠 SQL Analysis Highlights

The SQL script covers **12 query sections** demonstrating:

| Technique | Queries |
|-----------|---------|
| `GROUP BY` + `HAVING` | Category & regional aggregations |
| `INNER JOIN` | Quarterly YoY comparison |
| `LEFT JOIN` | Churned high-value customer detection |
| `Subqueries` | Above-average product filtering |
| `RANK()` / `ROW_NUMBER()` | Regional & product ranking |
| `SUM() OVER()` / `LAG()` | Running totals & MoM growth |
| `NTILE()` | Customer revenue quartile segmentation |
| `CASE` expressions | Discount band analysis |

**Key Queries:**
- Top 10 best-selling products
- Monthly revenue trends with MoM growth
- Regional performance ranking by year
- Customer contribution & lifetime value
- Revenue optimization opportunities (high-volume, low-margin products)

---

## 📈 EDA Visualizations

| # | Chart | Insight |
|---|-------|---------|
| 01 | Revenue & Profit Trend | Monthly trajectory over 4 years |
| 02 | Yearly Comparison | Annual revenue vs profit bars |
| 03 | Seasonal Pattern | Monthly averages reveal Nov-Dec peaks |
| 04 | Correlation Matrix | Sales-Profit relationship quantified |
| 05 | Sales vs Profit Scatter | Discount impact on profitability |
| 06 | Regional Performance | Revenue & margin by geography |
| 07 | Category Performance | Revenue vs profit by product type |
| 08 | Top 10 Products | Highest-revenue products ranked |
| 09 | Customer Segments | Segment revenue share & order values |
| 10 | Outlier Detection | Box plots by category and region |
| 11 | Discount Impact | Profit margin erosion by discount band |
| 12 | Day-of-Week Patterns | Order volume & revenue by weekday |

---

## 📊 Power BI Dashboard

### Pages

1. **Executive Summary** — KPI cards, revenue trends, regional & category breakdown
2. **Revenue Growth** — YoY comparison, MoM growth, seasonal patterns
3. **Product Performance** — Top products, category treemap, margin analysis
4. **Customer & Regional** — Segmentation, discount impact, shipping analysis

### Features

- ✅ KPI Cards (Revenue, Profit, Margin %, Orders, Customers)
- ✅ Dynamic Slicers (Year, Quarter, Region, Category, Segment)
- ✅ Cross-filtering between all visuals
- ✅ Drill-through navigation
- ✅ Conditional formatting (data bars, color scales)

---

## 💡 Key Insights

| Finding | Detail |
|---------|--------|
| 🏆 **Top Region** | East region leads in revenue with highest customer density |
| ⚠️ **Underperformer** | Central region shows lowest revenue and margin |
| 📅 **Seasonal Spikes** | November-December holiday peak + June-July summer bump |
| 💰 **Margin Leader** | Beauty & Health category has highest profit margins (35-65%) |
| 🎯 **Optimization** | ~15% revenue recovery opportunity from discount strategy refinement |
| 📉 **Discount Risk** | Orders with 21-30% discount show significantly compressed margins |

---

## 🎯 Business Impact

This project demonstrates:

- ✅ **Advanced SQL querying** — JOINs, window functions, subqueries, CTEs
- ✅ **Data cleaning & transformation** — handling 50K+ records at scale
- ✅ **Statistical analysis** — correlation, outlier detection, trend identification
- ✅ **Visual storytelling** — 12 publication-ready charts
- ✅ **Dashboard design** — interactive Power BI with KPIs and filters
- ✅ **Business acumen** — translating data into actionable recommendations

---

## 📜 License

This project is for educational and portfolio purposes.
