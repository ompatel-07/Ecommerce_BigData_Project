
import pandas as pd
import os
from collections import Counter

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

input_file = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Transactions.csv"
)

output_folder = os.path.join(
    project_folder,
    "output"
)

os.makedirs(output_folder, exist_ok=True)

print("Loading transaction dataset...")

df = pd.read_csv(input_file)

# Top customers
top_customers = (
    df.groupby("CustomerID")["InvoiceNo"]
    .count()
    .sort_values(ascending=False)
    .head(10)
)

top_customers.to_csv(
    os.path.join(output_folder, "top_customers_transactions.csv")
)

# Frequently purchased products
product_counter = Counter()

for products in df["Products"]:
    product_counter.update(set(products.split(" | ")))

top_products = pd.DataFrame(
    product_counter.most_common(10),
    columns=["Product", "Transaction_Count"]
)

top_products.to_csv(
    os.path.join(output_folder, "top_frequent_products.csv"),
    index=False
)

# Product pairs
pair_counter = Counter()

for products in df["Products"]:
    product_list = sorted(set(products.split(" | ")))

    for i in range(len(product_list)):
        for j in range(i + 1, len(product_list)):
            pair_counter[(product_list[i], product_list[j])] += 1

top_pairs = pd.DataFrame(
    [
        {
            "Product_1": pair[0],
            "Product_2": pair[1],
            "Transaction_Count": count
        }
        for pair, count in pair_counter.most_common(10)
    ]
)

top_pairs.to_csv(
    os.path.join(output_folder, "top_product_pairs.csv"),
    index=False+9
)

print("\nAnalysis results saved successfully!")
print("1. top_customers_transactions.csv")
print("2. top_frequent_products.csv")
print("3. top_product_pairs.csv")

print("\n========== SAVING COMPLETED ==========")
