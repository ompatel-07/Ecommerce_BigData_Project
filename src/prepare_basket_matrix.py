
import pandas as pd
import os

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

input_file = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Transactions.csv"
)

print("Loading transaction dataset...")

df = pd.read_csv(input_file)

# Convert each transaction into a product list
transactions = [
    products.split(" | ")
    for products in df["Products"].dropna()
]

# Calculate dataset details
total_transactions = len(transactions)

unique_products = set()
for basket in transactions:
    unique_products.update(basket)

basket_sizes = [len(basket) for basket in transactions]

print("\n========== BASKET DATASET SUMMARY ==========")
print("Total transactions:", total_transactions)
print("Unique products:", len(unique_products))
print("Average products per transaction:", round(
    sum(basket_sizes) / len(basket_sizes), 2
))
print("Minimum products in a transaction:", min(basket_sizes))
print("Maximum products in a transaction:", max(basket_sizes))

print("\nBasket preparation check completed successfully!")
