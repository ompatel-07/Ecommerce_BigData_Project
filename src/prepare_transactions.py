
import pandas as pd
import os

# Get project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Input and output file paths
input_file = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Cleaned.csv"
)

output_file = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Transactions.csv"
)

print("Loading cleaned dataset...")

# Load cleaned data
df = pd.read_csv(input_file, low_memory=False)

print("Original cleaned records:", len(df))

# Keep records with valid customer IDs
df = df.dropna(subset=["CustomerID"]).copy()

# Convert CustomerID into integer format
df["CustomerID"] = df["CustomerID"].astype(int)

# Remove extra spaces from product descriptions
df["Description"] = df["Description"].str.strip()

# Remove empty product descriptions
df = df[df["Description"] != ""]

# Group products by invoice number
transactions = (
    df.groupby(["InvoiceNo", "CustomerID"])["Description"]
    .apply(lambda products: sorted(set(products)))
    .reset_index()
)

# Keep invoices containing at least two different products
transactions = transactions[
    transactions["Description"].apply(len) >= 2
].copy()

# Save transaction data
transactions["Products"] = transactions["Description"].apply(
    lambda products: " | ".join(products)
)

transactions = transactions[
    ["InvoiceNo", "CustomerID", "Products"]
]

transactions.to_csv(output_file, index=False)

print("\n========== TRANSACTION PREPARATION RESULTS ==========")
print("Total transactions:", len(transactions))
print("Unique customers:", transactions["CustomerID"].nunique())
print("Unique invoices:", transactions["InvoiceNo"].nunique())

print("\nSample transactions:")
print(transactions.head(10).to_string(index=False))

print("\nTransaction dataset saved successfully!")
print(output_file)

print("\n========== PREPARATION COMPLETED ==========")
