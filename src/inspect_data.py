
import pandas as pd
import os

# Get the main project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Dataset file location
file_path = os.path.join(
    project_folder, "dataset", "Online_Retail.xlsx"
)

# Check and load dataset
if os.path.exists(file_path):

    print("Dataset file found successfully!")

    df = pd.read_excel(file_path)

    print("\n========== DATASET OVERVIEW ==========")

    # 1. Dataset size
    print("\n1. Number of rows and columns:")
    print(df.shape)

    # 2. Column names
    print("\n2. Column names:")
    print(df.columns.tolist())

    # 3. Missing values
    print("\n3. Missing values in each column:")
    print(df.isnull().sum())

    # 4. Duplicate records
    print("\n4. Number of duplicate records:")
    print(df.duplicated().sum())

    # 5. Cancelled transactions
    cancelled = df["InvoiceNo"].astype(str).str.startswith("C")

    print("\n5. Number of cancelled transactions:")
    print(cancelled.sum())

    # 6. Negative quantities
    print("\n6. Negative quantity records:")
    print((df["Quantity"] < 0).sum())


    # 7. Zero or negative prices
    print("\n7. Zero or negative price records:")
    print((df["UnitPrice"] <= 0).sum())

    print("\n========== INSPECTION COMPLETED ==========")

else:
    print("Dataset file not found. Please check the file location.")
