"""
Sales Data Generator
====================
Generates 50,000+ synthetic sales transaction records with realistic patterns
including seasonal trends, regional variation, and product-category correlations.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# ─── Configuration ───────────────────────────────────────────────────────────
NUM_RECORDS = 52_000
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2025, 12, 31)

REGIONS = {
    "North":     {"weight": 0.22, "multiplier": 1.10},
    "South":     {"weight": 0.20, "multiplier": 0.95},
    "East":      {"weight": 0.25, "multiplier": 1.15},
    "West":      {"weight": 0.18, "multiplier": 1.00},
    "Central":   {"weight": 0.15, "multiplier": 0.85},
}

PRODUCT_CATEGORIES = {
    "Electronics":     {"avg_price": 450, "std": 200, "margin": (0.10, 0.30)},
    "Clothing":        {"avg_price": 75,  "std": 40,  "margin": (0.25, 0.55)},
    "Home & Kitchen":  {"avg_price": 120, "std": 60,  "margin": (0.15, 0.40)},
    "Books":           {"avg_price": 25,  "std": 12,  "margin": (0.30, 0.60)},
    "Sports & Outdoors": {"avg_price": 95, "std": 50, "margin": (0.20, 0.45)},
    "Beauty & Health": {"avg_price": 55,  "std": 30,  "margin": (0.35, 0.65)},
    "Toys & Games":    {"avg_price": 40,  "std": 20,  "margin": (0.25, 0.50)},
    "Automotive":      {"avg_price": 200, "std": 100, "margin": (0.12, 0.28)},
}

PRODUCTS = {
    "Electronics":     ["Laptop", "Smartphone", "Tablet", "Headphones", "Smart Watch",
                        "Bluetooth Speaker", "Camera", "Monitor", "Keyboard", "Mouse"],
    "Clothing":        ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress",
                        "Hoodie", "Shorts", "Sweater", "Boots", "Cap"],
    "Home & Kitchen":  ["Blender", "Air Fryer", "Vacuum Cleaner", "Coffee Maker", "Toaster",
                        "Cookware Set", "Knife Set", "Bedding Set", "Lamp", "Rug"],
    "Books":           ["Fiction Novel", "Self-Help Book", "Cookbook", "Science Book", "Biography",
                        "Children's Book", "Mystery Novel", "Business Book", "Art Book", "History Book"],
    "Sports & Outdoors": ["Yoga Mat", "Dumbbells", "Running Shoes", "Bicycle", "Tent",
                          "Fitness Tracker", "Basketball", "Camping Gear", "Hiking Backpack", "Water Bottle"],
    "Beauty & Health": ["Face Cream", "Shampoo", "Perfume", "Sunscreen", "Vitamins",
                        "Hair Dryer", "Makeup Kit", "Electric Toothbrush", "Essential Oils", "Body Lotion"],
    "Toys & Games":    ["Board Game", "Puzzle", "Action Figure", "LEGO Set", "Doll",
                        "RC Car", "Card Game", "Stuffed Animal", "Building Blocks", "Drone Toy"],
    "Automotive":      ["Car Charger", "Dash Cam", "Tire Inflator", "Seat Cover", "Floor Mats",
                        "LED Headlights", "Oil Filter", "Brake Pads", "Car Wax", "Jump Starter"],
}

CUSTOMER_SEGMENTS = ["Consumer", "Corporate", "Home Office"]
SHIP_MODES = ["Standard Class", "Second Class", "First Class", "Same Day"]

# ─── Generate Data ───────────────────────────────────────────────────────────
print("Generating sales dataset...")

# Generate dates with seasonal weighting
days_range = (END_DATE - START_DATE).days
dates = []
for _ in range(NUM_RECORDS):
    day_offset = np.random.randint(0, days_range)
    d = START_DATE + timedelta(days=int(day_offset))
    month = d.month
    # Seasonal boost: Nov-Dec spike (holiday), slight bump in Jun-Jul
    seasonal_prob = {1: 0.7, 2: 0.65, 3: 0.75, 4: 0.8, 5: 0.85,
                     6: 0.95, 7: 0.95, 8: 0.85, 9: 0.8, 10: 0.85,
                     11: 1.2, 12: 1.35}
    if np.random.random() < seasonal_prob.get(month, 0.8) / 1.35:
        dates.append(d)
# Fill remaining to hit target
while len(dates) < NUM_RECORDS:
    day_offset = np.random.randint(0, days_range)
    dates.append(START_DATE + timedelta(days=int(day_offset)))

dates = sorted(dates[:NUM_RECORDS])

# Assign regions
region_names = list(REGIONS.keys())
region_weights = [REGIONS[r]["weight"] for r in region_names]
regions = np.random.choice(region_names, size=NUM_RECORDS, p=region_weights)

# Assign categories and products
category_names = list(PRODUCT_CATEGORIES.keys())
categories = np.random.choice(category_names, size=NUM_RECORDS)
products = [np.random.choice(PRODUCTS[cat]) for cat in categories]

# Generate customers (roughly 5,000 unique customers)
num_customers = 5000
customer_ids = [f"CUST-{i:05d}" for i in range(1, num_customers + 1)]
customers = np.random.choice(customer_ids, size=NUM_RECORDS)

# Customer segments
segments = np.random.choice(CUSTOMER_SEGMENTS, size=NUM_RECORDS, p=[0.52, 0.30, 0.18])

# Shipping
ship_modes = np.random.choice(SHIP_MODES, size=NUM_RECORDS, p=[0.45, 0.25, 0.20, 0.10])

# Generate quantities
quantities = np.random.randint(1, 8, size=NUM_RECORDS)

# Generate unit price based on category
unit_prices = []
for cat in categories:
    cfg = PRODUCT_CATEGORIES[cat]
    price = max(5, np.random.normal(cfg["avg_price"], cfg["std"]))
    unit_prices.append(round(price, 2))
unit_prices = np.array(unit_prices)

# Discount (0-30%, higher discounts less frequent)
discounts = np.random.choice(
    [0.0, 0.0, 0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30],
    size=NUM_RECORDS
)

# Sales amount
regional_mult = np.array([REGIONS[r]["multiplier"] for r in regions])
sales_amounts = np.round(unit_prices * quantities * (1 - discounts) * regional_mult, 2)

# Profit based on category margins
profits = []
for i in range(NUM_RECORDS):
    cat = categories[i]
    lo, hi = PRODUCT_CATEGORIES[cat]["margin"]
    margin = np.random.uniform(lo, hi)
    # Discounted items have squeezed margins
    effective_margin = margin - discounts[i] * 0.5
    profit = round(sales_amounts[i] * effective_margin, 2)
    profits.append(profit)
profits = np.array(profits)

# Build DataFrame
df = pd.DataFrame({
    "Order_ID":         [f"ORD-{i+1:06d}" for i in range(NUM_RECORDS)],
    "Order_Date":       dates,
    "Customer_ID":      customers,
    "Customer_Segment": segments,
    "Region":           regions,
    "Product_Category": categories,
    "Product_Name":     products,
    "Quantity":         quantities,
    "Unit_Price":       unit_prices,
    "Discount":         discounts,
    "Sales_Amount":     sales_amounts,
    "Profit":           profits,
    "Ship_Mode":        ship_modes,
})

# Add derived columns
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year"]       = df["Order_Date"].dt.year
df["Month"]      = df["Order_Date"].dt.month
df["Quarter"]    = df["Order_Date"].dt.quarter
df["Day_of_Week"] = df["Order_Date"].dt.day_name()

# ─── Save ────────────────────────────────────────────────────────────────────
output_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(output_dir, "sales_data.csv")
df.to_csv(csv_path, index=False)

print(f"✅  Dataset generated: {len(df):,} records → {csv_path}")
print(f"    Columns: {list(df.columns)}")
print(f"    Date range: {df['Order_Date'].min().date()} → {df['Order_Date'].max().date()}")
print(f"    Unique customers: {df['Customer_ID'].nunique():,}")
print(f"    Total sales: ${df['Sales_Amount'].sum():,.2f}")
print(f"    Total profit: ${df['Profit'].sum():,.2f}")
