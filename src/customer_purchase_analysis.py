
import pandas as pd
import os
from collections import Counter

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

# 1. Top customers by number of transactions
top_customers = (
    df.groupby("CustomerID")["InvoiceNo"]
    .count()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 CUSTOMERS ==========")
print(top_customers)

# 2. Count product occurrences across invoices
product_counter = Counter()

for products in df["Products"]:
    product_list = products.split(" | ")
    product_counter.update(set(product_list))

print("\n========== TOP 10 FREQUENTLY PURCHASED PRODUCTS ==========")

for product, count in product_counter.most_common(10):
    print(product, ":", count, "transactions")

# 3. Average number of products per transaction
product_counts = df["Products"].apply(
    lambda x: len(set(x.split(" | ")))
)

print("\n========== TRANSACTION SUMMARY ==========")
print("Total transactions:", len(df))
print("Average products per transaction:", round(product_counts.mean(), 2))
print("Maximum products in one transaction:", product_counts.max())
print("Minimum products in one transaction:", product_counts.min())

# 4. Most common product pairs
pair_counter = Counter()

for products in df["Products"]:
    product_list = sorted(set(products.split(" | ")))

    for i in range(len(product_list)):
        for j in range(i + 1, len(product_list)):
            pair_counter[(product_list[i], product_list[j])] += 1

print("\n========== TOP 10 PRODUCT PAIRS ==========")

for pair, count in pair_counter.most_common(10):
    print(pair, ":", count, "transactions")

print("\n========== CUSTOMER ANALYSIS COMPLETED ==========")
