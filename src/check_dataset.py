
import pandas as pd
import os

# Dataset location
file_path = "../dataset/Online_Retail.xlsx"

# Check whether the file exists
if os.path.exists(file_path):
    print("Dataset file found successfully!")

    # Read Excel dataset
    df = pd.read_excel(file_path)

    # Display first five records
    print("\nFirst 5 records:")
    print(df.head())

    # Display dataset information
    print("\nDataset information:")
    print(df.info())

    # Display number of rows and columns
    print("\nDataset shape:")
    print(df.shape)

else:
    print("Dataset file not found. Please check the file location.")
