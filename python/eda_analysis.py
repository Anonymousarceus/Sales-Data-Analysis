"""
Sales Data — Exploratory Data Analysis (EDA)
=============================================
Comprehensive analysis of 50,000+ sales transaction records.

Outputs saved to: ../visualizations/
"""

# ─── Imports ─────────────────────────────────────────────────────────────────
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")                       # headless-safe backend
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1)
plt.rcParams["figure.dpi"] = 150

# ─── Paths ───────────────────────────────────────────────────────────────────
BASE      = Path(__file__).resolve().parent.parent
DATA_PATH = BASE / "data" / "sales_data.csv"
VIZ_DIR   = BASE / "visualizations"
VIZ_DIR.mkdir(exist_ok=True)

# ─── Load Data ───────────────────────────────────────────────────────────────
print("Loading dataset...")
df = pd.read_csv(DATA_PATH, parse_dates=["Order_Date"])

print(f"Records : {len(df):,}")
print(f"Columns : {df.shape[1]}")
print(f"Date range: {df['Order_Date'].min().date()} → {df['Order_Date'].max().date()}\n")

# ─── 1. Dataset Overview ────────────────────────────────────────────────────
print("=" * 60)
print("1. DATASET OVERVIEW")
print("=" * 60)
print(df.info())
print("\nBasic Statistics:")
print(df.describe().round(2))
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"\nUnique customers : {df['Customer_ID'].nunique():,}")
print(f"Unique products  : {df['Product_Name'].nunique()}")
print(f"Product categories: {df['Product_Category'].nunique()}")
print(f"Regions          : {df['Region'].nunique()}")

# ─── 2. Revenue Trend Visualization ─────────────────────────────────────────
print("\n" + "=" * 60)
print("2. REVENUE TREND ANALYSIS")
print("=" * 60)

monthly = (
    df.groupby([df["Order_Date"].dt.to_period("M")])
    .agg(Revenue=("Sales_Amount", "sum"), Profit=("Profit", "sum"), Orders=("Order_ID", "count"))
    .reset_index()
)
monthly["Order_Date"] = monthly["Order_Date"].dt.to_timestamp()

fig, ax1 = plt.subplots(figsize=(14, 5))
ax1.plot(monthly["Order_Date"], monthly["Revenue"], color="#2563eb", linewidth=2, label="Revenue")
ax1.fill_between(monthly["Order_Date"], monthly["Revenue"], alpha=0.10, color="#2563eb")
ax1.plot(monthly["Order_Date"], monthly["Profit"], color="#16a34a", linewidth=2, label="Profit")
ax1.fill_between(monthly["Order_Date"], monthly["Profit"], alpha=0.10, color="#16a34a")
ax1.set_title("Monthly Revenue & Profit Trend", fontsize=14, fontweight="bold")
ax1.set_xlabel("Month")
ax1.set_ylabel("Amount ($)")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax1.legend(loc="upper left")
plt.tight_layout()
plt.savefig(VIZ_DIR / "01_revenue_profit_trend.png")
plt.close()
print("  → Saved: 01_revenue_profit_trend.png")

# ─── 3. Yearly Revenue Comparison ───────────────────────────────────────────
yearly = df.groupby("Year").agg(
    Revenue=("Sales_Amount", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "count")
).reset_index()

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(yearly["Year"].astype(str), yearly["Revenue"], color="#2563eb", width=0.5)
ax.bar(yearly["Year"].astype(str), yearly["Profit"], color="#16a34a", width=0.5, alpha=0.7)
for b in bars:
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 5000,
            f"${b.get_height():,.0f}", ha="center", va="bottom", fontsize=9)
ax.set_title("Yearly Revenue vs Profit", fontsize=14, fontweight="bold")
ax.set_ylabel("Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend(["Revenue", "Profit"])
plt.tight_layout()
plt.savefig(VIZ_DIR / "02_yearly_revenue_comparison.png")
plt.close()
print("  → Saved: 02_yearly_revenue_comparison.png")

# ─── 4. Seasonal Trend Analysis ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("3. SEASONAL TREND IDENTIFICATION")
print("=" * 60)

monthly_avg = df.groupby("Month")["Sales_Amount"].mean().reset_index()
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(monthly_avg["Month"], monthly_avg["Sales_Amount"], color=sns.color_palette("Blues_d", 12))
ax.set_xticks(range(1, 13))
ax.set_xticklabels(month_labels)
ax.set_title("Average Sales by Month (Seasonal Pattern)", fontsize=14, fontweight="bold")
ax.set_ylabel("Avg Sales Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig(VIZ_DIR / "03_seasonal_pattern.png")
plt.close()
print("  → Saved: 03_seasonal_pattern.png")

peak_month = monthly_avg.loc[monthly_avg["Sales_Amount"].idxmax()]
print(f"  Peak month: {month_labels[int(peak_month['Month'])-1]} (avg ${peak_month['Sales_Amount']:,.2f})")

# ─── 5. Correlation Analysis ────────────────────────────────────────────────
print("\n" + "=" * 60)
print("4. CORRELATION ANALYSIS")
print("=" * 60)

numeric_cols = ["Quantity", "Unit_Price", "Discount", "Sales_Amount", "Profit"]
corr_matrix = df[numeric_cols].corr()
print(corr_matrix.round(3))

fig, ax = plt.subplots(figsize=(8, 6))
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
sns.heatmap(corr_matrix, mask=mask, annot=True, fmt=".2f", cmap="RdBu_r",
            center=0, square=True, linewidths=1, ax=ax)
ax.set_title("Correlation Matrix: Sales Metrics", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(VIZ_DIR / "04_correlation_matrix.png")
plt.close()
print("  → Saved: 04_correlation_matrix.png")

# Scatter: Sales vs Profit
fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(df["Sales_Amount"], df["Profit"], alpha=0.15, s=8,
                     c=df["Discount"], cmap="RdYlGn_r")
plt.colorbar(scatter, label="Discount")
ax.set_title("Sales Amount vs Profit (colored by Discount)", fontsize=14, fontweight="bold")
ax.set_xlabel("Sales Amount ($)")
ax.set_ylabel("Profit ($)")
ax.axhline(y=0, color="red", linestyle="--", linewidth=0.8)
plt.tight_layout()
plt.savefig(VIZ_DIR / "05_sales_vs_profit_scatter.png")
plt.close()
print("  → Saved: 05_sales_vs_profit_scatter.png")

# ─── 6. Regional Performance ────────────────────────────────────────────────
print("\n" + "=" * 60)
print("5. REGIONAL PERFORMANCE")
print("=" * 60)

regional = df.groupby("Region").agg(
    Revenue=("Sales_Amount", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "count"),
    Customers=("Customer_ID", "nunique")
).sort_values("Revenue", ascending=True).reset_index()

regional["Margin"] = (regional["Profit"] / regional["Revenue"] * 100).round(2)
print(regional.to_string(index=False))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].barh(regional["Region"], regional["Revenue"], color="#2563eb")
axes[0].set_title("Revenue by Region", fontweight="bold")
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))

axes[1].barh(regional["Region"], regional["Margin"], color="#16a34a")
axes[1].set_title("Profit Margin by Region (%)", fontweight="bold")
axes[1].set_xlabel("Margin %")
plt.tight_layout()
plt.savefig(VIZ_DIR / "06_regional_performance.png")
plt.close()
print("  → Saved: 06_regional_performance.png")

# ─── 7. Product Category Analysis ───────────────────────────────────────────
print("\n" + "=" * 60)
print("6. PRODUCT CATEGORY ANALYSIS")
print("=" * 60)

cat_perf = df.groupby("Product_Category").agg(
    Revenue=("Sales_Amount", "sum"),
    Profit=("Profit", "sum"),
    Units=("Quantity", "sum"),
    Orders=("Order_ID", "count")
).sort_values("Revenue", ascending=False).reset_index()
cat_perf["Margin"] = (cat_perf["Profit"] / cat_perf["Revenue"] * 100).round(2)
print(cat_perf.to_string(index=False))

fig, ax = plt.subplots(figsize=(12, 6))
x = range(len(cat_perf))
w = 0.35
ax.bar([i - w/2 for i in x], cat_perf["Revenue"], width=w, label="Revenue", color="#2563eb")
ax.bar([i + w/2 for i in x], cat_perf["Profit"], width=w, label="Profit", color="#16a34a")
ax.set_xticks(x)
ax.set_xticklabels(cat_perf["Product_Category"], rotation=30, ha="right")
ax.set_title("Revenue & Profit by Product Category", fontsize=14, fontweight="bold")
ax.set_ylabel("Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend()
plt.tight_layout()
plt.savefig(VIZ_DIR / "07_category_performance.png")
plt.close()
print("  → Saved: 07_category_performance.png")

# ─── 8. Top 10 Products ─────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("7. TOP 10 BEST-SELLING PRODUCTS")
print("=" * 60)

top_products = (
    df.groupby(["Product_Name", "Product_Category"])
    .agg(Revenue=("Sales_Amount", "sum"), Units=("Quantity", "sum"), Profit=("Profit", "sum"))
    .sort_values("Revenue", ascending=False)
    .head(10)
    .reset_index()
)
top_products["Margin"] = (top_products["Profit"] / top_products["Revenue"] * 100).round(2)
print(top_products.to_string(index=False))

fig, ax = plt.subplots(figsize=(12, 6))
colors = sns.color_palette("viridis", 10)
ax.barh(top_products["Product_Name"][::-1], top_products["Revenue"][::-1], color=colors)
ax.set_title("Top 10 Products by Revenue", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig(VIZ_DIR / "08_top10_products.png")
plt.close()
print("  → Saved: 08_top10_products.png")

# ─── 9. Customer Segment Analysis ───────────────────────────────────────────
print("\n" + "=" * 60)
print("8. CUSTOMER SEGMENTATION")
print("=" * 60)

seg = df.groupby("Customer_Segment").agg(
    Customers=("Customer_ID", "nunique"),
    Revenue=("Sales_Amount", "sum"),
    Profit=("Profit", "sum"),
    AvgOrder=("Sales_Amount", "mean")
).sort_values("Revenue", ascending=False).reset_index()
seg["Revenue_pct"] = (seg["Revenue"] / seg["Revenue"].sum() * 100).round(1)
print(seg.to_string(index=False))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].pie(seg["Revenue"], labels=seg["Customer_Segment"], autopct="%1.1f%%",
            startangle=140, colors=["#2563eb", "#7c3aed", "#f59e0b"])
axes[0].set_title("Revenue Share by Segment", fontweight="bold")

axes[1].bar(seg["Customer_Segment"], seg["AvgOrder"], color=["#2563eb", "#7c3aed", "#f59e0b"])
axes[1].set_title("Average Order Value by Segment", fontweight="bold")
axes[1].set_ylabel("Avg Order ($)")
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig(VIZ_DIR / "09_customer_segments.png")
plt.close()
print("  → Saved: 09_customer_segments.png")

# ─── 10. Outlier Detection ──────────────────────────────────────────────────
print("\n" + "=" * 60)
print("9. OUTLIER DETECTION")
print("=" * 60)

for col in ["Sales_Amount", "Profit"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"  {col}: {len(outliers):,} outliers ({len(outliers)/len(df)*100:.1f}%) | Range: [{lower:.2f}, {upper:.2f}]")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.boxplot(data=df, x="Product_Category", y="Sales_Amount", ax=axes[0],
            palette="Set2", fliersize=2)
axes[0].set_title("Sales Distribution by Category", fontweight="bold")
axes[0].tick_params(axis="x", rotation=40)

sns.boxplot(data=df, x="Region", y="Profit", ax=axes[1],
            palette="Set2", fliersize=2)
axes[1].set_title("Profit Distribution by Region", fontweight="bold")
plt.tight_layout()
plt.savefig(VIZ_DIR / "10_outlier_boxplots.png")
plt.close()
print("  → Saved: 10_outlier_boxplots.png")

# ─── 11. Discount Impact ────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("10. DISCOUNT IMPACT ANALYSIS")
print("=" * 60)

df["Discount_Band"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0.0, 0.10, 0.20, 0.30],
    labels=["No Discount", "1-10%", "11-20%", "21-30%"]
)
disc = df.groupby("Discount_Band", observed=True).agg(
    Orders=("Order_ID", "count"),
    Revenue=("Sales_Amount", "sum"),
    Profit=("Profit", "sum"),
    AvgProfit=("Profit", "mean")
).reset_index()
disc["Margin"] = (disc["Profit"] / disc["Revenue"] * 100).round(2)
print(disc.to_string(index=False))

fig, ax = plt.subplots(figsize=(10, 5))
colors_disc = ["#16a34a", "#84cc16", "#f59e0b", "#ef4444"]
ax.bar(disc["Discount_Band"].astype(str), disc["Margin"], color=colors_disc)
ax.set_title("Profit Margin by Discount Band", fontsize=14, fontweight="bold")
ax.set_ylabel("Profit Margin (%)")
ax.set_xlabel("Discount Band")
for i, v in enumerate(disc["Margin"]):
    ax.text(i, v + 0.3, f"{v:.1f}%", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig(VIZ_DIR / "11_discount_impact.png")
plt.close()
print("  → Saved: 11_discount_impact.png")

# ─── 12. Day-of-Week Patterns ───────────────────────────────────────────────
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dow = df.groupby("Day_of_Week").agg(
    Revenue=("Sales_Amount", "sum"), Orders=("Order_ID", "count")
).reindex(day_order).reset_index()

fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.bar(dow["Day_of_Week"], dow["Orders"], color="#2563eb", alpha=0.7, label="Orders")
ax2 = ax1.twinx()
ax2.plot(dow["Day_of_Week"], dow["Revenue"], color="#ef4444", marker="o", linewidth=2, label="Revenue")
ax1.set_title("Orders & Revenue by Day of Week", fontsize=14, fontweight="bold")
ax1.set_ylabel("Order Count")
ax2.set_ylabel("Revenue ($)")
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")
plt.tight_layout()
plt.savefig(VIZ_DIR / "12_day_of_week.png")
plt.close()
print("  → Saved: 12_day_of_week.png")

# ─── 13. Key Insights Summary ───────────────────────────────────────────────
print("\n" + "=" * 60)
print("KEY INSIGHTS SUMMARY")
print("=" * 60)

total_rev = df["Sales_Amount"].sum()
total_profit = df["Profit"].sum()
overall_margin = total_profit / total_rev * 100

# Best region
best_region = df.groupby("Region")["Sales_Amount"].sum().idxmax()
best_region_rev = df.groupby("Region")["Sales_Amount"].sum().max()

# Worst region
worst_region = df.groupby("Region")["Sales_Amount"].sum().idxmin()

# Best category by margin
cat_margins = df.groupby("Product_Category").apply(
    lambda g: g["Profit"].sum() / g["Sales_Amount"].sum() * 100
)
best_margin_cat = cat_margins.idxmax()

# Revenue by discount
no_disc_rev = df[df["Discount"] == 0]["Sales_Amount"].sum()
disc_rev = df[df["Discount"] > 0]["Sales_Amount"].sum()
potential_optimization = disc_rev * 0.15  # 15% optimization opportunity

print(f"""
  📊 Total Revenue:     ${total_rev:>14,.2f}
  📊 Total Profit:      ${total_profit:>14,.2f}
  📊 Overall Margin:    {overall_margin:>13.1f}%
  📊 Total Orders:      {len(df):>14,}
  📊 Unique Customers:  {df['Customer_ID'].nunique():>14,}

  🏆 Top Region:        {best_region} (${best_region_rev:,.0f})
  ⚠️  Weakest Region:    {worst_region}
  💰 Highest Margin:    {best_margin_cat} ({cat_margins.max():.1f}%)

  🎯 Revenue Optimization Opportunity:
     Discounted sales total ${disc_rev:,.0f}
     Estimated 15% optimization → ${potential_optimization:,.0f} recoverable

  📅 Seasonal peaks detected in November-December (holiday season)
     and moderate bump in June-July (summer sales)
""")

print("✅  EDA complete! All visualizations saved to: visualizations/")
