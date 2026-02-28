"""
Power BI Data Preparation
=========================
Generates pre-aggregated CSV files optimized for Power BI dashboard import.
These files feed the KPI cards, charts, and dynamic filters.
"""

import pandas as pd
import numpy as np
from pathlib import Path

BASE      = Path(__file__).resolve().parent.parent
DATA_PATH = BASE / "data" / "sales_data.csv"
OUT_DIR   = BASE / "powerbi"
OUT_DIR.mkdir(exist_ok=True)

print("Loading dataset...")
df = pd.read_csv(DATA_PATH, parse_dates=["Order_Date"])

# ─── 1. KPI Summary Table ───────────────────────────────────────────────────
kpi = pd.DataFrame([{
    "Total_Revenue":      round(df["Sales_Amount"].sum(), 2),
    "Total_Profit":       round(df["Profit"].sum(), 2),
    "Profit_Margin_Pct":  round(df["Profit"].sum() / df["Sales_Amount"].sum() * 100, 2),
    "Total_Orders":       len(df),
    "Unique_Customers":   df["Customer_ID"].nunique(),
    "Avg_Order_Value":    round(df["Sales_Amount"].mean(), 2),
    "Avg_Profit_Per_Order": round(df["Profit"].mean(), 2),
}])
kpi.to_csv(OUT_DIR / "kpi_summary.csv", index=False)
print("  → kpi_summary.csv")

# ─── 2. Monthly Revenue & Profit (for line chart) ───────────────────────────
monthly = (
    df.assign(Year_Month=df["Order_Date"].dt.to_period("M").astype(str))
    .groupby("Year_Month")
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "count"),
        Avg_Order_Value=("Sales_Amount", "mean"),
    )
    .round(2)
    .reset_index()
)
monthly.to_csv(OUT_DIR / "monthly_trends.csv", index=False)
print("  → monthly_trends.csv")

# ─── 3. Regional Performance ────────────────────────────────────────────────
regional = (
    df.groupby("Region")
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "count"),
        Customers=("Customer_ID", "nunique"),
        Units_Sold=("Quantity", "sum"),
    )
    .round(2)
    .reset_index()
)
regional["Profit_Margin_Pct"] = (regional["Profit"] / regional["Revenue"] * 100).round(2)
regional.to_csv(OUT_DIR / "regional_performance.csv", index=False)
print("  → regional_performance.csv")

# ─── 4. Category Performance ────────────────────────────────────────────────
category = (
    df.groupby("Product_Category")
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "count"),
        Units_Sold=("Quantity", "sum"),
    )
    .round(2)
    .reset_index()
)
category["Profit_Margin_Pct"] = (category["Profit"] / category["Revenue"] * 100).round(2)
category.to_csv(OUT_DIR / "category_performance.csv", index=False)
print("  → category_performance.csv")

# ─── 5. Top Products ────────────────────────────────────────────────────────
top_products = (
    df.groupby(["Product_Name", "Product_Category"])
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum"),
    )
    .round(2)
    .sort_values("Revenue", ascending=False)
    .head(25)
    .reset_index()
)
top_products["Profit_Margin_Pct"] = (top_products["Profit"] / top_products["Revenue"] * 100).round(2)
top_products.to_csv(OUT_DIR / "top_products.csv", index=False)
print("  → top_products.csv")

# ─── 6. Customer Segment Analysis ───────────────────────────────────────────
segment = (
    df.groupby("Customer_Segment")
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Customers=("Customer_ID", "nunique"),
        Orders=("Order_ID", "count"),
        Avg_Order_Value=("Sales_Amount", "mean"),
    )
    .round(2)
    .reset_index()
)
segment["Revenue_Share_Pct"] = (segment["Revenue"] / segment["Revenue"].sum() * 100).round(2)
segment.to_csv(OUT_DIR / "customer_segments.csv", index=False)
print("  → customer_segments.csv")

# ─── 7. Quarterly YoY Comparison ────────────────────────────────────────────
quarterly = (
    df.groupby(["Year", "Quarter"])
    .agg(Revenue=("Sales_Amount", "sum"), Profit=("Profit", "sum"))
    .round(2)
    .reset_index()
)
quarterly.to_csv(OUT_DIR / "quarterly_trends.csv", index=False)
print("  → quarterly_trends.csv")

# ─── 8. Discount Impact ─────────────────────────────────────────────────────
df["Discount_Band"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0.0, 0.10, 0.20, 0.30],
    labels=["No Discount", "1-10%", "11-20%", "21-30%"]
)
discount = (
    df.groupby("Discount_Band", observed=True)
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "count"),
    )
    .round(2)
    .reset_index()
)
discount["Profit_Margin_Pct"] = (discount["Profit"] / discount["Revenue"] * 100).round(2)
discount.to_csv(OUT_DIR / "discount_analysis.csv", index=False)
print("  → discount_analysis.csv")

# ─── 9. Ship Mode Breakdown ─────────────────────────────────────────────────
shipping = (
    df.groupby("Ship_Mode")
    .agg(
        Revenue=("Sales_Amount", "sum"),
        Orders=("Order_ID", "count"),
        Avg_Order=("Sales_Amount", "mean"),
    )
    .round(2)
    .reset_index()
)
shipping.to_csv(OUT_DIR / "shipping_analysis.csv", index=False)
print("  → shipping_analysis.csv")

# ─── 10. Full dataset (cleaned, for Power BI direct import) ─────────────────
df_export = df.drop(columns=["Discount_Band"], errors="ignore")
df_export.to_csv(OUT_DIR / "sales_data_clean.csv", index=False)
print("  → sales_data_clean.csv (full dataset for Power BI)")

print("\n✅  All Power BI data files generated in: powerbi/")
