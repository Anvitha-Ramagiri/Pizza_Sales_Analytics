import os
import pandas as pd
import matplotlib.pyplot as plt


# Create Images Folder
os.makedirs("images", exist_ok=True)

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("cleaned_pizza_sales.csv")
print("Generating Visualizations...")

# ==========================================
# Chart 1 : Revenue by Category
# ==========================================

category_sales = df.groupby("pizza_category")["total_price"].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Revenue by Pizza Category")
plt.xlabel("Pizza Category")
plt.ylabel("Revenue")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("images/category_sales.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 2 : Revenue by Pizza Size
# ==========================================

size_sales = df.groupby("pizza_size")["total_price"].sum().sort_values(ascending=False)

plt.figure(figsize=(6,6))
plt.pie(
    size_sales,
    labels=size_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Revenue by Pizza Size")
plt.tight_layout()
plt.savefig("images/pizza_size.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 3 : Quantity Sold by Category
# ==========================================

category_quantity = df.groupby("pizza_category")["quantity"].sum()

plt.figure(figsize=(8,5))
category_quantity.plot(kind="bar")
plt.title("Quantity Sold by Category")
plt.xlabel("Pizza Category")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("images/category_quantity.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 4 : Top 10 Best Selling Pizzas
# ==========================================

top10 = (
    df.groupby("pizza_name")["quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,6))
top10.plot(kind="barh")
plt.title("Top 10 Best Selling Pizzas")
plt.xlabel("Quantity Sold")
plt.ylabel("Pizza Name")
plt.tight_layout()
plt.savefig("images/top10_pizzas.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 5 : Top 10 Revenue Generating Pizzas
# ==========================================

top_revenue = (
    df.groupby("pizza_name")["total_price"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,6))
top_revenue.plot(kind="bar")
plt.title("Top 10 Revenue Generating Pizzas")
plt.xlabel("Pizza Name")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("images/top10_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 6 : Revenue by Pizza Size
# ==========================================

plt.figure(figsize=(8,5))
size_sales.plot(kind="bar")
plt.title("Revenue by Pizza Size")
plt.xlabel("Pizza Size")
plt.ylabel("Revenue")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("images/size_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 7 : Monthly Revenue
# ==========================================

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_sales = (
    df.groupby("Month_Name")["total_price"]
      .sum()
      .reindex(month_order)
      .dropna()
)

plt.figure(figsize=(10,5))
plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("images/monthly_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 8 : Daily Revenue
# ==========================================

day_order = [
    "Monday","Tuesday","Wednesday",
    "Thursday","Friday","Saturday","Sunday"
]

daily_sales = (
    df.groupby("Day_Name")["total_price"]
      .sum()
      .reindex(day_order)
)

plt.figure(figsize=(8,5))
daily_sales.plot(kind="bar")
plt.title("Daily Revenue")
plt.xlabel("Day")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/daily_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 9 : Orders by Hour
# ==========================================

hourly_orders = df.groupby("Hour")["order_id"].count()

plt.figure(figsize=(10,5))
plt.plot(
    hourly_orders.index,
    hourly_orders.values,
    marker="o"
)
plt.title("Orders by Hour")
plt.xlabel("Hour")
plt.ylabel("Orders")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/hourly_orders.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 10 : Revenue by Hour
# ==========================================

hourly_revenue = df.groupby("Hour")["total_price"].sum()

plt.figure(figsize=(10,5))
plt.plot(
    hourly_revenue.index,
    hourly_revenue.values,
    marker="o"
)
plt.title("Revenue by Hour")
plt.xlabel("Hour")
plt.ylabel("Revenue")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/hourly_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 11 : Revenue Distribution
# ==========================================

plt.figure(figsize=(8,5))
plt.hist(df["total_price"], bins=20)
plt.title("Revenue Distribution")
plt.xlabel("Total Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("images/revenue_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 12 : Box Plot
# ==========================================

plt.figure(figsize=(6,5))
plt.boxplot(df["total_price"])
plt.title("Box Plot of Revenue")
plt.ylabel("Total Price")
plt.tight_layout()
plt.savefig("images/boxplot_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Chart 13 : Revenue Contribution by Category
# ==========================================

contribution = category_sales / category_sales.sum() * 100

plt.figure(figsize=(7,7))
plt.pie(
    contribution,
    labels=contribution.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Revenue Contribution by Category")
plt.tight_layout()
plt.savefig("images/category_contribution.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================================
# Project Completed
# ==========================================
print("All Charts Generated Successfully!")
print("Images saved inside the 'images' folder.")
