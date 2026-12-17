
import pandas as pd
import os

# Find project directory
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Input dataset
input_file = os.path.join(
    project_folder, "dataset", "Online_Retail.xlsx"
)

# Output cleaned dataset
output_file = os.path.join(
    project_folder, "dataset", "Online_Retail_Cleaned.csv"
)

print("Loading original dataset...")

df = pd.read_excel(input_file)

print("Original dataset shape:", df.shape)

# 1. Remove exact duplicate records
df = df.drop_duplicates()

# 2. Remove rows without product descriptions
df = df.dropna(subset=["Description"])

# 3. Remove cancelled invoices
df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

# 4. Remove negative or zero quantities
df = df[df["Quantity"] > 0]

# 5. Remove zero or negative prices
df = df[df["UnitPrice"] > 0]

# 6. Remove rows with blank product descriptions
df["Description"] = df["Description"].astype(str).str.strip()
df = df[df["Description"] != ""]

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\n========== CLEANING RESULTS ==========")

print("Cleaned dataset shape:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nRemaining duplicate records:")
print(df.duplicated().sum())

print("\nCleaned dataset saved successfully!")
print(output_file)

print("\n========== DATA CLEANING COMPLETED ==========")
