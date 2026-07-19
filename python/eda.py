
import pandas as pd
import numpy as np

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("cleaned_pizza_sales.csv")

print("=" * 60)
print("      PIZZA SALES EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ==========================================
# Dataset Information
# ==========================================

print("\nDataset Shape :", df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

# ==========================================
# KPI 1 : Total Revenue
# ==========================================

total_revenue = df["total_price"].sum()

print("\n1. Total Revenue")
print(f"₹ {total_revenue:,.2f}")

# ==========================================
# KPI 2 : Total Orders
# ==========================================

total_orders = df["order_id"].nunique()

print("\n2. Total Orders")
print(total_orders)

# ==========================================
# KPI 3 : Total Pizzas Sold
# ==========================================

total_pizzas = df["quantity"].sum()

print("\n3. Total Pizzas Sold")
print(total_pizzas)

# ==========================================
# KPI 4 : Average Order Value
# ==========================================

average_order_value = total_revenue / total_orders

print("\n4. Average Order Value")
print(f"₹ {average_order_value:.2f}")

# ==========================================
# KPI 5 : Average Pizza Price
# ==========================================

average_price = df["unit_price"].mean()

print("\n5. Average Pizza Price")
print(f"₹ {average_price:.2f}")

# ==========================================
# KPI 6 : Highest Order Value
# ==========================================

highest_order = df["total_price"].max()

print("\n6. Highest Order Value")
print(f"₹ {highest_order:.2f}")

# ==========================================
# KPI 7 : Lowest Order Value
# ==========================================

lowest_order = df["total_price"].min()

print("\n7. Lowest Order Value")
print(f"₹ {lowest_order:.2f}")

# ==========================================
# KPI 8 : Revenue by Category
# ==========================================

print("\n8. Revenue by Category")

category_revenue = (
    df.groupby("pizza_category")["total_price"]
      .sum()
      .sort_values(ascending=False)
)

print(category_revenue)

# ==========================================
# KPI 9 : Quantity by Category
# ==========================================

print("\n9. Quantity Sold by Category")

category_quantity = (
    df.groupby("pizza_category")["quantity"]
      .sum()
      .sort_values(ascending=False)
)

print(category_quantity)

# ==========================================
# KPI 10 : Revenue by Pizza Size
# ==========================================

print("\n10. Revenue by Pizza Size")

size_revenue = (
    df.groupby("pizza_size")["total_price"]
      .sum()
      .sort_values(ascending=False)
)

print(size_revenue)

# ==========================================
# KPI 11 : Quantity by Pizza Size
# ==========================================

print("\n11. Quantity by Pizza Size")

size_quantity = (
    df.groupby("pizza_size")["quantity"]
      .sum()
      .sort_values(ascending=False)
)

print(size_quantity)

# ==========================================
# KPI 12 : Top 10 Best Selling Pizzas
# ==========================================

print("\n12. Top 10 Best Selling Pizzas")

top10 = (
    df.groupby("pizza_name")["quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top10)

# ==========================================
# KPI 13 : Bottom 10 Selling Pizzas
# ==========================================

print("\n13. Bottom 10 Selling Pizzas")

bottom10 = (
    df.groupby("pizza_name")["quantity"]
      .sum()
      .sort_values()
      .head(10)
)

print(bottom10)

# ==========================================
# KPI 14 : Top 10 Revenue Generating Pizzas
# ==========================================

print("\n14. Top 10 Revenue Generating Pizzas")

pizza_revenue = (
    df.groupby("pizza_name")["total_price"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(pizza_revenue)

# ==========================================
# KPI 15 : Monthly Revenue
# ==========================================

print("\n15. Monthly Revenue")

monthly_revenue = (
    df.groupby("Month_Name")["total_price"]
      .sum()
)

print(monthly_revenue)

# ==========================================
# KPI 16 : Daily Revenue
# ==========================================

print("\n16. Daily Revenue")

daily_revenue = (
    df.groupby("Day_Name")["total_price"]
      .sum()
)

print(daily_revenue)

# ==========================================
# KPI 17 : Hourly Orders
# ==========================================

print("\n17. Orders by Hour")

hourly_orders = (
    df.groupby("Hour")["order_id"]
      .count()
)

print(hourly_orders)

# ==========================================
# KPI 18 : Hourly Revenue
# ==========================================

print("\n18. Revenue by Hour")

hourly_revenue = (
    df.groupby("Hour")["total_price"]
      .sum()
)

print(hourly_revenue)

# ==========================================
# KPI 19 : Weekend vs Weekday Sales
# ==========================================

df["Sales_Type"] = np.where(
    df["Day_Name"].isin(["Saturday", "Sunday"]),
    "Weekend",
    "Weekday"
)

print("\n19. Weekend vs Weekday Revenue")

week_sales = (
    df.groupby("Sales_Type")["total_price"]
      .sum()
)

print(week_sales)

# ==========================================
# KPI 20 : Category Contribution
# ==========================================

print("\n20. Revenue Contribution (%)")

contribution = (
    category_revenue / total_revenue * 100
).round(2)

print(contribution)

# ==========================================
# KPI 21 : Most Ordered Pizza Size
# ==========================================

print("\n21. Most Ordered Pizza Size")

print(df["pizza_size"].value_counts())

# ==========================================
# KPI 22 : Total Pizza Types
# ==========================================

print("\n22. Total Pizza Types")

print(df["pizza_name"].nunique())

# ==========================================
# KPI 23 : Total Categories
# ==========================================

print("\n23. Total Categories")

print(df["pizza_category"].nunique())

# ==========================================
# KPI 24 : Total Pizza Sizes
# ==========================================

print("\n24. Total Pizza Sizes")

print(df["pizza_size"].nunique())

# ==========================================
# KPI 25 : Most Expensive Pizza
# ==========================================

print("\n25. Most Expensive Pizza")

expensive = (
    df.groupby("pizza_name")["unit_price"]
      .max()
      .sort_values(ascending=False)
      .head(5)
)

print(expensive)

# ==========================================
# Save Reports
# ==========================================

category_revenue.to_csv("category_revenue.csv")
size_revenue.to_csv("size_revenue.csv")
monthly_revenue.to_csv("monthly_revenue.csv")
daily_revenue.to_csv("daily_revenue.csv")
hourly_revenue.to_csv("hourly_revenue.csv")
top10.to_csv("top10_pizzas.csv")

# ==========================================
# End
# ==========================================

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)