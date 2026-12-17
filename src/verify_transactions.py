
import pandas as pd
import os

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

file_path = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Transactions.csv"
)

print("Loading transaction dataset...")

df = pd.read_csv(file_path)

print("\n========== TRANSACTION DATA VERIFICATION ==========")

print("\n1. Dataset shape:")
print(df.shape)

print("\n2. Column names:")
print(df.columns.tolist())

print("\n3. Missing values:")
print(df.isnull().sum())

print("\n4. Duplicate transactions:")
print(df.duplicated(subset=["InvoiceNo"]).sum())

print("\n5. Number of unique customers:")
print(df["CustomerID"].nunique())

print("\n6. Sample transaction records:")
print(df.head(5).to_string(index=False))

print("\n7. Number of products in first five transactions:")
for index, row in df.head(5).iterrows():
    products = row["Products"].split(" | ")
    print(row["InvoiceNo"], ":", len(products), "products")

print("\n========== VERIFICATION COMPLETED ==========")
