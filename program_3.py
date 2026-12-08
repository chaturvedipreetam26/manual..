# Experiment 3
# a. Choose a dataset from Kaggle (e.g., Titanic, Customer Churn, or House Prices). Load the
#    dataset in Python, inspect its structure, understand the features, and perform preliminary
#    exploration to identify data types, missing values, and basic statistics.
# b. Using a selected Kaggle dataset, write a Python program to determine the total number of
#    records (rows) and features (columns), and identify the data type of each feature, classifying
#    it as numerical or categorical.

# ==========================================
# Program 3a: Titanic Dataset Exploration
# ==========================================
import pandas as pd

# Load the dataset
df = pd.read_csv("titanic.csv")

# Display basic information
print("=== Dataset Overview ===")
print(df.head())

print("\n=== Dataset Information ===")
print(df.info())

# Check missing values
print("\n=== Missing Values per Column ===")
print(df.isnull().sum())

# Statistical summary
print("\n=== Statistical Summary ===")
print(df.describe())

# Categorical columns overview
print("\n=== Unique Values in Categorical Columns ===")
for col in df.select_dtypes(include='object').columns:
    print(f"{col}: {df[col].nunique()} unique values")

# Basic Insights
print("\n=== Basic Insights ===")
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")
print(f"Duplicate Records: {df.duplicated().sum()}")


# ==========================================
# Program 3b: Titanic Dataset Exploration - Structure & Feature Type Identification
# ==========================================
import pandas as pd
from google.colab import files

uploaded = files.upload()
df = pd.read_csv("titanic.csv")

print("\n===== Dataset Dimensions =====")
print(f"Total Records (Rows): {df.shape[0]}")
print(f"Total Features (Columns): {df.shape[1]}")

print("\n===== Feature Data Types =====")
print(df.dtypes)

numerical_features = df.select_dtypes(
    include=['int64', 'float64']
).columns.tolist()

categorical_features = df.select_dtypes(
    include=['object']
).columns.tolist()

print("\n===== Feature Classification =====")
print(f"Numerical Features ({len(numerical_features)}): {numerical_features}")
print(f"Categorical Features ({len(categorical_features)}): {categorical_features}")

print("\n===== Summary =====")
print(f"Total Numerical Features: {len(numerical_features)}")
print(f"Total Categorical Features: {len(categorical_features)}")

feature_summary = pd.DataFrame({
    'Feature': df.columns,
    'Data Type': df.dtypes.astype(str),
    'Category': [
        'Numerical' if col in numerical_features
        else 'Categorical' for col in df.columns
    ]
})

print("\n===== Feature Summary Table =====")
print(feature_summary)
