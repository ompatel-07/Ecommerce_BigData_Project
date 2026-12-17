# E-Commerce Big Data Analytics and Product Recommendation System Using Python

## Project Information

- University: Rivier University
- Program: MS in Applied Artificial Intelligence
- Course: COMP-670 – Big Data Systems
- Semester: Fall 2026
- Professor: Dr. Bhumip Khasnabish
- Team Members: OM PATEL and MOIN SHAIK
- Project Duration: 6 Weeks

## Project Overview

This project analyzes e-commerce transaction data to understand customer purchasing behavior, identify frequently purchased products, and generate product recommendations using the Apriori algorithm and association rule mining.

An interactive Streamlit dashboard allows users to explore analytical results and receive product recommendations.

## Project Objectives

- Clean and process a large retail dataset.
- Analyze customer purchasing behavior.
- Identify frequently purchased products.
- Perform market basket analysis.
- Generate association rules and product recommendations.
- Develop an interactive analytics dashboard.

## Dataset

The project uses the publicly available UCI Online Retail Dataset.

- Original Records: 541,909
- Original Columns: 8
- Dataset Period: December 2010 to December 2011

Dataset Source:
https://archive.ics.uci.edu/dataset/352/online+retail

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- MLxtend
- Streamlit
- PyCharm
- GitHub
- Excel and CSV files

## Project Workflow

1. Dataset Collection
2. Dataset Investigation
3. Data Cleaning
4. Exploratory Data Analysis
5. Transaction Preparation
6. Customer and Product Analysis
7. Basket Matrix Preparation
8. Apriori Algorithm
9. Association Rule Mining
10. Product Recommendation
11. Streamlit Dashboard

## Project Structure

    Ecommerce_BigData_Project/
    ├── dataset/
    ├── output/
    ├── src/
    ├── README.md
    ├── requirements.txt
    └── .gitignore

## Project Results

| Metric | Result |
|---|---:|
| Original Dataset Records | 541,909 |
| Cleaned Dataset Records | 524,878 |
| Records Removed | 17,031 |
| Total Prepared Transactions | 17,125 |
| Unique Customers | 4,238 |
| Unique Products in Basket Matrix | 3,859 |
| Frequent Itemsets | 1,133 |
| Association Rules | 758 |
| Dashboard Pages | 4 |

## Recommendation Example

Selected Product: HERB MARKER ROSEMARY

| Recommended Product | Confidence | Lift |
|---|---:|---:|
| HERB MARKER THYME | 92.63% | 85.29 |
| HERB MARKER PARSLEY | 91.58% | 83.87 |
| HERB MARKER BASIL | 90.53% | 82.90 |
| HERB MARKER MINT | 91.05% | 81.64 |

Confidence represents historical product purchasing relationships, not prediction accuracy.

## Dashboard Features

The Streamlit application includes four interactive pages:

1. Dashboard Overview
2. Product Analytics
3. Customer Insights
4. Product Recommendations

## Installation and Execution

Install the required Python libraries:

    pip install -r requirements.txt

Ensure the required processed datasets and analytical CSV files are available in the dataset and output folders.

Run the Streamlit application from the project root directory:

    python -m streamlit run src/app.py

Open the dashboard in your browser:

    http://localhost:8501

## Business Applications

- Product recommendations
- Cross-selling
- Customer purchasing analysis
- Inventory planning
- Product bundling
- Data-driven decision-making

## Future Improvements

- Real-time product recommendations
- Personalized recommendation systems
- Cloud and database integration
- Advanced recommendation algorithms
- Distributed big data processing
- Recommendation performance evaluation

## References

- UCI Online Retail Dataset:
  https://archive.ics.uci.edu/dataset/352/online+retail
- Python:
  https://docs.python.org/3/
- Pandas:
  https://pandas.pydata.org/docs/
- MLxtend:
  https://rasbt.github.io/mlxtend/
- Streamlit:
  https://docs.streamlit.io/

## Acknowledgment

This project was developed as part of the Big Data Systems course at Rivier University. AI assistance was used to support technical understanding, and troubleshooting.

## Disclaimer

This project is developed for academic and educational purposes.

## Dataset License and Attribution

Chen, D. (2015). Online Retail [Dataset].
UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33

The original dataset is licensed under Creative Commons
Attribution 4.0 International (CC BY 4.0).
https://creativecommons.org/licenses/by/4.0/

The dataset was cleaned, transformed, filtered, and
aggregated for academic analysis and product recommendations.
