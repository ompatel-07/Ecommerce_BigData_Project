
from pathlib import Path

import pandas as pd
import streamlit as st

# =====================================================
# 1. PROJECT PATHS
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_DIR / "dataset"
OUTPUT_DIR = PROJECT_DIR / "output"
CHART_DIR = OUTPUT_DIR / "charts"


# =====================================================
# 2. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Retail Analytics | E-Commerce",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 3. PREMIUM BLACK AND GOLD THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #101010;
    color: #F5F5F5;
}

[data-testid="stSidebar"] {
    background-color: #181818;
    border-right: 1px solid #8C7135;
}

[data-testid="stSidebar"] * {
    color: #E8D5A3;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #D4AF37;
    margin-bottom: 5px;
}

.subtitle {
    color: #B8B8B8;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    color: #D4AF37;
    font-size: 24px;
    font-weight: 700;
    margin-top: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #242424, #171717);
    border: 1px solid #8C7135;
    border-radius: 14px;
    padding: 20px;
    min-height: 120px;
    box-shadow: 0 4px 12px rgba(212, 175, 55, 0.08);
}

.metric-label {
    color: #D6C18A;
    font-size: 14px;
}

.metric-value {
    color: #F5D77A;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.info-card {
    background-color: #1C1C1C;
    border: 1px solid #705B2D;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 12px;
}

div[data-testid="stMetric"] {
    background-color: #1C1C1C;
    border: 1px solid #705B2D;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #D6C18A;
}

div[data-testid="stMetricValue"] {
    color: #F5D77A;
}

.stButton > button {
    background: linear-gradient(135deg, #B08D2D, #D4AF37);
    color: #111111;
    border: 1px solid #E6C65A;
    border-radius: 9px;
    padding: 9px 20px;
    font-weight: 800;
}

.stButton > button:hover {
    background: #F5D77A;
    color: #111111;
    border: 1px solid #FFFFFF;
}

div[data-baseweb="select"] > div {
    background-color: #242424;
    border-color: #8C7135;
}

[data-testid="stDataFrame"] {
    border: 1px solid #705B2D;
    border-radius: 10px;
}

hr {
    border-color: #705B2D;
}

.footer {
    color: #A99A72;
    text-align: center;
    font-size: 13px;
    padding: 20px 0;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. LOAD PROJECT DATA
# =====================================================

@st.cache_data
def load_data():

    files = {
        "transactions": DATASET_DIR / "Online_Retail_Transactions.csv",
        "cleaned": DATASET_DIR / "Online_Retail_Cleaned.csv",
        "rules": OUTPUT_DIR / "association_rules.csv",
        "frequent": OUTPUT_DIR / "frequent_itemsets.csv",
        "recommendations": OUTPUT_DIR / "test_recommendations.csv",
        "products": OUTPUT_DIR / "top_frequent_products.csv",
        "customers": OUTPUT_DIR / "top_customers_transactions.csv",
        "pairs": OUTPUT_DIR / "top_product_pairs.csv"
    }

    data = {}

    for name, path in files.items():

        if path.exists():
            data[name] = pd.read_csv(path, low_memory=False)
        else:
            data[name] = pd.DataFrame()

    return data


data = load_data()


# =====================================================
# 5. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# 🛒 RETAIL ANALYTICS")

    st.caption("PREMIUM E-COMMERCE INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard Overview",
            "Product Analytics",
            "Customer Insights",
            "Product Recommendations"
        ]
    )

    st.divider()

    st.markdown("### PROJECT INFORMATION")

    st.caption("UCI Online Retail Dataset")
    st.caption("Python | Pandas | Apriori | Streamlit")

    st.divider()

    st.caption("OM PATEL & MOIN SHAIK")
    st.caption("Rivier University")
    st.caption("Fall 2026")


# =====================================================
# 6. DASHBOARD HEADER
# =====================================================

st.markdown(
    '<div class="main-title">'
    'E-Commerce Big Data Analytics'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Product intelligence and shopping pattern discovery'
    '</div>',
    unsafe_allow_html=True
)


# =====================================================
# 7. DASHBOARD OVERVIEW
# =====================================================

if page == "Dashboard Overview":

    st.markdown(
        '<div class="section-title">Project Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Explore retail transactions, customer purchasing patterns "
        "and product recommendations."
    )

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Original Records", "541,909"),
        ("Cleaned Records", f"{len(data['cleaned']):,}"),
        ("Transactions", f"{len(data['transactions']):,}"),
        ("Association Rules", f"{len(data['rules']):,}")
    ]

    for col, (label, value) in zip(
        [col1, col2, col3, col4],
        metrics
    ):

        with col:

            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📦 Frequent Itemsets")

        st.metric(
            "Products and Combinations",
            f"{len(data['frequent']):,}"
        )

    with col2:

        st.markdown("### 👥 Unique Customers")

        if not data["transactions"].empty:

            count = data["transactions"]["CustomerID"].nunique()

            st.metric("Customers", f"{count:,}")

        else:

            st.metric("Customers", "N/A")

    st.markdown("---")

    st.markdown("### 🔄 Project Workflow")

    workflow = [
        "01  Data Collection",
        "02  Data Cleaning",
        "03  Transaction Preparation",
        "04  Customer and Product Analysis",
        "05  Apriori Algorithm",
        "06  Association Rule Generation",
        "07  Product Recommendations"
    ]

    for item in workflow:

        st.markdown(
            f'<div class="info-card">{item}</div>',
            unsafe_allow_html=True
        )


# =====================================================
# 8. PRODUCT ANALYTICS
# =====================================================

elif page == "Product Analytics":

    st.markdown(
        '<div class="section-title">Product Analytics</div>',
        unsafe_allow_html=True
    )

    products = data["products"]
    pairs = data["pairs"]
    frequent = data["frequent"]

    if not products.empty:

        st.markdown("### 🏆 Top Frequently Purchased Products")

        st.bar_chart(
            products.head(10).set_index("Product")[
                "Transaction_Count"
            ],
            color="#D4AF37"
        )

        st.markdown("### Product Details")

        st.dataframe(
            products.head(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("Product data is unavailable.")

    st.markdown("---")

    if not pairs.empty:

        st.markdown(
            "### 🔗 Frequently Purchased Product Pairs"
        )

        st.dataframe(
            pairs.drop(
                columns=["Unnamed: 0"],
                errors="ignore"
            ).head(10),
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    if not frequent.empty:

        st.markdown("### Frequent Itemsets")

        st.dataframe(
            frequent.head(10),
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# 9. CUSTOMER INSIGHTS
# =====================================================

elif page == "Customer Insights":

    st.markdown(
        '<div class="section-title">Customer Insights</div>',
        unsafe_allow_html=True
    )

    customers = data["customers"]

    if not customers.empty:

        st.markdown(
            "### 👥 Top Customers by Transaction Count"
        )

        customer_counts = customers.copy()

        customer_counts["CustomerID"] = (
            customer_counts["CustomerID"].astype(str)
        )

        st.bar_chart(
            customer_counts.head(10).set_index(
                "CustomerID"
            )["InvoiceNo"],
            color="#D4AF37"
        )

        st.dataframe(
            customer_counts.head(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("Customer analysis data is unavailable.")

    st.markdown("---")

    st.markdown("### 📈 Existing Project Charts")

    charts = {
        "Monthly Sales": "monthly_sales.png",
        "Sales by Country": "sales_by_country.png",
        "Top Products": "top_10_products.png",
        "Top Customers": "top_customers.png"
    }

    for title, filename in charts.items():

        chart_path = CHART_DIR / filename

        if chart_path.exists():

            st.markdown(f"#### {title}")

            st.image(
                str(chart_path),
                use_container_width=True
            )


# =====================================================
# 10. PRODUCT RECOMMENDATIONS
# =====================================================

elif page == "Product Recommendations":

    st.markdown(
        '<div class="section-title">'
        'Product Recommendation Engine'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Select a product to discover other products "
        "frequently purchased together."
    )

    rules = data["rules"]

    if not rules.empty:

        available_products = sorted(
            rules["Antecedents"].dropna().unique().tolist()
        )

        selected_product = st.selectbox(
            "🔍 Search or select a product",
            available_products
        )

        if st.button("Generate Recommendations"):

            results = rules[
                rules["Antecedents"] == selected_product
            ].copy()

            results = results.sort_values(
                by="confidence",
                ascending=False
            )

            if not results.empty:

                st.success(
                    f"Recommendations found for {selected_product}"
                )

                for _, row in results.head(5).iterrows():

                    st.markdown(
                        f'<div class="info-card">'
                        f'<h3 style="color:#D4AF37;">'
                        f'🛍️ {row["Consequents"]}'
                        f'</h3></div>',
                        unsafe_allow_html=True
                    )

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Confidence",
                        f'{row["confidence"] * 100:.2f}%'
                    )

                    col2.metric(
                        "Support",
                        f'{row["support"] * 100:.4f}%'
                    )

                    col3.metric(
                        "Lift",
                        f'{row["lift"]:.2f}'
                    )

                    st.divider()

                st.markdown("### 📋 Recommendation Details")

                st.dataframe(
                    results.head(5),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.warning(
                    "No recommendations found for this product."
                )

    else:

        st.warning(
            "Association rules data is unavailable."
        )


# =====================================================
# 11. FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div class="footer">
    E-Commerce Big Data Recommendation System<br>
    OM PATEL & MOIN SHAIK | Rivier University | Fall 2026
</div>
""", unsafe_allow_html=True)
