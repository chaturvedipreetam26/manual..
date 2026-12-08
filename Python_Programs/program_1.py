# Experiment 1
# a. Write a Python program to import a structured dataset representing organizational sales
#    performance over multiple time periods. Ensure the dataset is loaded correctly and display
#    its basic information.
# b. Write a Python program to create a Data Frame from the imported dataset and perform data
#    exploration. Compute summary statistics, examine the dataset's structure, and identify key
#    characteristics to understand the sales data.

# ==========================================
# Program 1a: Import Dataset & Basic Info
# ==========================================
import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display first few records
print("First 5 Records of the Dataset:\n")
print(df.head())

# Display basic information
print("\n--- Basic Information About the Dataset ---\n")
df.info()

# Display shape and column names
print("\nShape of Dataset (Rows, Columns):", df.shape)
print("Column Names:", df.columns.tolist())


# ==========================================
# Program 1b: Data Exploration & Summary Statistics
# ==========================================
import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display first few records
print("First 5 Records of the Dataset:\n")
print(df.head())

# Examine structure and data types
print("\n--- Structure and Data Types ---\n")
df.info()

# Compute summary statistics
print("\n--- Summary Statistics of Numerical Columns ---\n")
print(df.describe())

# Check missing values
print("\n--- Missing Values in Each Column ---\n")
print(df.isnull().sum())

# Display unique categorical values
print("\n--- Unique Values in Each Categorical Column ---\n")
print("Regions:", df['Region'].unique())
print("Months:", df['Month'].unique())
print("Products:", df['Product'].unique())

# Count of records per region
print("\n--- Sales Count by Region ---\n")
print(df['Region'].value_counts())
