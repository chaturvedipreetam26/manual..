# Experiment 2
# a. Write a Python program to compute Key Performance Indicators (KPIs) for organizational
#    sales data, including Monthly average sales, Identification of peak performing and
#    underperforming months.
# b. Write a Python program to calculate the percentage growth rate in sales across consecutive
#    months using the same sales dataset, and interpret the results to understand sales trends and
#    support data-driven decision-making.

# ==========================================
# Program 2a: Compute Sales KPIs
# ==========================================
import pandas as pd

# Step 1: Create a sample dataset
data = {
    'Month': ['January', 'February', 'March', 'April', 'May', 'June',
              'July', 'August', 'September', 'October', 'November', 'December'],
    'Sales': [50000, 42000, 61000, 48000, 75000, 67000, 56000, 70000, 64000, 81000, 73000, 90000]
}

# Step 2: Create a DataFrame
df = pd.DataFrame(data)

# Step 3: Compute KPIs
# (a) Monthly average sales
avg_sales = df['Sales'].mean()

# (b) Identify peak performing month
peak_month = df.loc[df['Sales'].idxmax()]

# (c) Identify underperforming month
low_month = df.loc[df['Sales'].idxmin()]

# Step 4: Display Results
print("=== Sales KPI Report ===")
print(f"Monthly Average Sales: {avg_sales:.2f}")
print(f"Peak Performing Month: {peak_month['Month']} with {peak_month['Sales']}")
print(f"Underperforming Month: {low_month['Month']} with {low_month['Sales']}")


# ==========================================
# Program 2b: Percentage Growth Rate Calculation
# ==========================================
import pandas as pd

# Step 1: Create dataset
data = {
    'Month': ['January', 'February', 'March', 'April', 'May', 'June',
              'July', 'August', 'September', 'October', 'November', 'December'],
    'Sales': [50000, 42000, 61000, 48000, 75000, 67000, 56000, 70000, 64000, 81000, 73000, 90000]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Calculate percentage growth rate
df['Growth_Rate (%)'] = df['Sales'].pct_change() * 100

# Step 4: Display the results
print("Monthly Sales Growth Report")
print(df)

# Step 5: Interpret results
average_growth = df['Growth_Rate (%)'].mean()
print(f"\nAverage Monthly Growth Rate: {average_growth:.2f}%")

# Step 6: Identify trend
if average_growth > 0:
    print("Overall Trend: Positive sales growth")
else:
    print("Overall Trend: Negative sales trend")
