
import pandas as pd
import os

# Get project directory
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Cleaned dataset path
file_path = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Cleaned.csv"
)

print("Checking cleaned dataset...")

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    print("\nCleaned dataset loaded successfully!")

    print("\n1. Dataset shape:")
    print(df.shape)

    print("\n2. First five records:")
    print(df.head())

    print("\n3. Column names:")
    print(df.columns.tolist())

    print("\n4. Missing values:")
    print(df.isnull().sum())

    print("\n5. Duplicate records:")
    print(df.duplicated().sum())

    print("\n6. Negative quantities:")
    print((df["Quantity"] < 0).sum())

    print("\n7. Zero or negative prices:")
    print((df["UnitPrice"] <= 0).sum())

    print("\n========== VERIFICATION COMPLETED ==========")

else:
    print("Cleaned dataset file not found!")

