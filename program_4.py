# Experiment 4
# a. Write a Python program to load a sample dataset (e.g., CSV or Excel file) and display the
#    data types of all columns. Analyze the output to determine which columns are numerical,
#    categorical, or object type, which will help in selecting appropriate data processing and
#    analysis techniques.
# b. Write a Python program to load a dataset, detect any missing values in each column, and
#    calculate summary statistics (mean, median, standard deviation, minimum, maximum) for
#    numerical features. Analyze the results to understand data quality and distribution before
#    further processing.

# ==========================================
# Program 4a: Column Data Types Analysis
# ==========================================
import pandas as pd

# Read the uploaded dataset (supports CSV or Excel)
filename = "sample_data.csv"
if filename.endswith('.csv'):
    df = pd.read_csv(filename)
elif filename.endswith(('.xls', '.xlsx')):
    df = pd.read_excel(filename)

# Preview of Dataset
print("\n=== Preview of Dataset ===")
print(df.head())

# Display data types
print("\n=== Data Types of Columns ===")
print(df.dtypes)

# Classify columns
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

# Display results
print("\n=== Classification of Columns ===")
print(f"Numerical Columns ({len(numerical_cols)}): {numerical_cols}")
print(f"Categorical/Object Columns ({len(categorical_cols)}): {categorical_cols}")


# ==========================================
# Program 4b: Detect Missing Values & Compute Summary Statistics
# ==========================================
import pandas as pd

# Read dataset
filename = "sample_data.csv"
df = pd.read_csv(filename)

# Preview
print("\n=== Preview of Dataset ===")
print(df.head())

# Missing values
print("\n=== Missing Values in Each Column ===")
missing_values = df.isnull().sum()
print(missing_values)

# Percentage of missing values
print("\n=== Percentage of Missing Values ===")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

# Summary statistics for numerical columns
print("\n=== Summary Statistics for Numerical Columns ===")
summary_stats = df.describe().T
summary_stats['median'] = df.median(numeric_only=True)
summary_stats = summary_stats[['mean', 'median', 'std', 'min', 'max']]
print(summary_stats)
