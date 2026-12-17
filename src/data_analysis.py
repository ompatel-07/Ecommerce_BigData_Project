
import pandas as pd
import matplotlib.pyplot as plt
import os

# Find project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Dataset location
file_path = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Cleaned.csv"
)

# Output folder
output_folder = os.path.join(
    project_folder, "output", "charts"
)

os.makedirs(output_folder, exist_ok=True)

# Load cleaned dataset
print("Loading cleaned dataset...")

df = pd.read_csv(file_path, low_memory=False)

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate total sales
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

print("\nDataset loaded successfully!")
print("Total records:", len(df))

# --------------------------------
# 1. TOP 10 POPULAR PRODUCTS
# --------------------------------

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Popular Products:")
print(top_products)

plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Popular Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "top_10_products.png")
)

plt.show()

# --------------------------------
# 2. SALES BY COUNTRY
# --------------------------------

country_sales = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Sales:")
print(country_sales)

plt.figure(figsize=(12, 6))
country_sales.plot(kind="bar")

plt.title("Top 10 Countries by Sales")
plt.xlabel("Country")
plt.ylabel("Total Sales (£)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "sales_by_country.png")
)

plt.show()

# --------------------------------
# 3. MONTHLY SALES TRENDS
# --------------------------------

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = (
    df.groupby("Month")["TotalSales"]
    .sum()
)

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trends")
plt.xlabel("Month")
plt.ylabel("Total Sales (£)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "monthly_sales.png")
)

plt.show()

# --------------------------------
# 4. CUSTOMER PURCHASING BEHAVIOR
# --------------------------------

customer_sales = (
    df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Sales:")
print(customer_sales)

plt.figure(figsize=(12, 6))
customer_sales.plot(kind="bar")

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales (£)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "top_customers.png")
)

plt.show()

print("\n========== DATA ANALYSIS COMPLETED ==========")
print("Charts saved in:", output_folder)
