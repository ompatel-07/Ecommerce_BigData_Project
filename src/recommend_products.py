
import pandas as pd
import os

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

input_file = os.path.join(
    project_folder,
    "output",
    "association_rules.csv"
)

output_file = os.path.join(
    project_folder,
    "output",
    "test_recommendations.csv"
)

print("Loading association rules...")

rules = pd.read_csv(input_file)


def recommend_products(product_name, number_of_recommendations=5):

    product_name = product_name.strip().upper()

    recommendations = rules[
        rules["Antecedents"].str.upper() == product_name
    ].copy()

    recommendations = recommendations.sort_values(
        by=["lift", "confidence"],
        ascending=False
    )

    recommendations = recommendations.drop_duplicates(
        subset=["Consequents"]
    ).head(number_of_recommendations)

    if recommendations.empty:
        print("\nNo recommendations found for:", product_name)
        return

    recommendations = recommendations[
        ["Antecedents", "Consequents", "support", "confidence", "lift"]
    ]

    print("\nRecommendations for:", product_name)
    print(recommendations.to_string(index=False))

    recommendations.to_csv(output_file, index=False)

    print("\nRecommendations saved to:", output_file)


recommend_products("HERB MARKER ROSEMARY")

print("\nRecommendation system completed successfully!")
