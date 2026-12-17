
import pandas as pd
import os

# Locate the project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Load cleaned dataset
file_path = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Cleaned.csv"
)

print("Loading cleaned dataset...")
df = pd.read_csv(file_path, low_memory=False)

# Find the unusually high-quantity product
product_name = "PAPER CRAFT , LITTLE BIRDIE"

product_data = df[
    df["Description"].str.strip() == product_name
].copy()

print("\n========== PRODUCT INVESTIGATION ==========")

print("\nProduct:", product_name)
print("Total quantity sold:", product_data["Quantity"].sum())
print("Number of transaction records:", len(product_data))

print("\nIndividual transaction records:")

columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]

print(
    product_data[columns]
    .sort_values(by="Quantity", ascending=False)
    .to_string(index=False)
)

print("\n========== INVESTIGATION COMPLETED ==========")
