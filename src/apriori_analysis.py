
import pandas as pd
import os
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

input_file = os.path.join(
    project_folder,
    "dataset",
    "Online_Retail_Transactions.csv"
)

output_folder = os.path.join(project_folder, "output")
os.makedirs(output_folder, exist_ok=True)

print("Loading transaction dataset...")

df = pd.read_csv(input_file)

transactions = [
    products.split(" | ")
    for products in df["Products"].dropna()
]

print("Preparing basket matrix...")

encoder = TransactionEncoder()
encoded_array = encoder.fit(transactions).transform(transactions)

basket_matrix = pd.DataFrame(
    encoded_array,
    columns=encoder.columns_
)

print("Basket matrix shape:", basket_matrix.shape)

print("\nRunning Apriori algorithm...")

frequent_itemsets = apriori(
    basket_matrix,
    min_support=0.01,
    use_colnames=True,
    max_len=3
)

frequent_itemsets["Product_Count"] = (
    frequent_itemsets["itemsets"].apply(len)
)

frequent_itemsets["Products"] = (
    frequent_itemsets["itemsets"].apply(
        lambda items: " | ".join(sorted(items))
    )
)

frequent_itemsets = frequent_itemsets[
    ["Products", "Product_Count", "support"]
]

frequent_itemsets = frequent_itemsets.sort_values(
    by="support",
    ascending=False
)

output_file = os.path.join(
    output_folder,
    "frequent_itemsets.csv"
)

frequent_itemsets.to_csv(output_file, index=False)

print("\n========== APRIORI RESULTS ==========")
print("Total frequent itemsets:", len(frequent_itemsets))

print("\nTop 10 frequent itemsets:")
print(frequent_itemsets.head(10).to_string(index=False))

print("\nResults saved to:", output_file)
print("\nApriori analysis completed successfully!")
