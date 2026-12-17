
import pandas as pd
import os
from mlxtend.frequent_patterns import association_rules

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

input_file = os.path.join(
    project_folder,
    "output",
    "frequent_itemsets.csv"
)

output_folder = os.path.join(project_folder, "output")

print("Loading frequent itemsets...")

df = pd.read_csv(input_file)

# Convert product strings back into frozensets
df["itemsets"] = df["Products"].apply(
    lambda products: frozenset(products.split(" | "))
)

print("Generating association rules...")

rules = association_rules(
    df[["support", "itemsets"]],
    metric="confidence",
    min_threshold=0.30
)

# Keep useful columns
rules["Antecedents"] = rules["antecedents"].apply(
    lambda items: " | ".join(sorted(items))
)

rules["Consequents"] = rules["consequents"].apply(
    lambda items: " | ".join(sorted(items))
)

rules = rules[
    [
        "Antecedents",
        "Consequents",
        "support",
        "confidence",
        "lift"
    ]
]

rules = rules.sort_values(
    by="lift",
    ascending=False
)

output_file = os.path.join(
    output_folder,
    "association_rules.csv"
)

rules.to_csv(output_file, index=False)

print("\n========== ASSOCIATION RULE RESULTS ==========")
print("Total association rules:", len(rules))

print("\nTop 10 association rules:")
print(rules.head(10).to_string(index=False))

print("\nResults saved to:", output_file)
print("\nAssociation rule generation completed!")
