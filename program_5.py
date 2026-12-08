# Experiment 5
# a. Write a Python program to compute the mean and median of a given set of students' marks.
#    Analyze the results and comment on any differences observed between the mean and median
#    values, highlighting possible skewness in the dataset.
# b. Write a Python program to determine the skewness of a dataset containing students' marks.
#    Use the calculated skewness to explain whether the data is positively skewed, negatively
#    skewed, or symmetric, and discuss the implications for data interpretation.

# ==========================================
# Program 5a: Mean and Median of Students' Marks
# ==========================================
import pandas as pd

# Create dataset
marks = [45, 55, 60, 62, 65, 68, 70, 72, 75, 76, 80, 85, 90, 95, 98]
marks_series = pd.Series(marks)

# Compute Mean and Median
mean_marks = marks_series.mean()
median_marks = marks_series.median()

# Display results
print("=== Students' Marks ===")
print(marks)
print("\n=== Statistical Results ===")
print(f"Mean of Marks: {mean_marks:.2f}")
print(f"Median of Marks: {median_marks:.2f}")

# Interpretation
print("\n=== Interpretation ===")
if mean_marks > median_marks:
    print("The mean is greater than the median. The data is positively skewed (right-skewed).")
elif mean_marks < median_marks:
    print("The mean is less than the median. The data is negatively skewed (left-skewed).")
else:
    print("The mean and median are equal. The data is symmetric (no skewness).")


# ==========================================
# Program 5b: Determine Skewness of Students' Marks
# ==========================================
import pandas as pd
from scipy.stats import skew

# Create dataset
marks = [45, 50, 52, 55, 60, 62, 65, 70, 72, 75, 76, 80, 85, 90, 95, 98]
marks_series = pd.Series(marks)

# Compute skewness
skew_value = marks_series.skew()

# Display results
print("=== Students' Marks ===")
print(marks)
print("\n=== Skewness Calculation ===")
print(f"Skewness Value: {skew_value:.3f}")

# Interpretation
print("\n=== Interpretation ===")
if skew_value > 0:
    print("The data is Positively Skewed (Right-Skewed).")
    print("Most students scored below the mean, but a few high scores pulled the mean upward.")
elif skew_value < 0:
    print("The data is Negatively Skewed (Left-Skewed).")
    print("Most students scored above the mean, but a few low scores pulled the mean downward.")
else:
    print("The data is Symmetric (No Skewness).")
    print("The distribution of marks is balanced around the mean.")
