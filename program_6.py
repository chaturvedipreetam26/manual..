# Experiment 6
# To explore a dataset using Pandas by performing statistical operations, descriptive analysis,
# and univariate/bivariate statistical measures.

# ==========================================
# Program 6a: Univariate and Bivariate Plots (Marks Dataset)
# ==========================================
import pandas as pd
from matplotlib import pyplot as plt

col_list = ['id', 'name', 'gender', 'physics', 'chemistry', 'maths', 'biology', 'language', 'selected']
df = pd.read_csv('marks1.csv', usecols=col_list)
print(df)

# Create a histogram for physics marks
marks1 = df['physics'].values.tolist()
marks_scored = df['physics'].hist()
plt.title('Histogram for Physics Marks')
plt.xlabel('Physics Marks')
plt.ylabel('Frequency of Physics Marks')
plt.show()

# Create a scatter plot for Physics Vs Chemistry marks
chemistry1 = df['chemistry'].values.tolist()
print(chemistry1)
plt.scatter(chemistry1, marks1, alpha=0.5)
plt.title('Scatter plot chemistry vs physics')
plt.xlabel('Chemistry')
plt.ylabel('Physics')
plt.show()

# Create a Box plot
df.plot.box(title="Box and whisker plot of Marks", grid=False)
plt.show(block=True)

# Create a pie chart for selected based on Gender
sums = df.selected.groupby(df.gender).sum()
plt.pie(sums, labels=sums.index)
plt.show()

# Multiplots: Box Plot for the dataset
df.plot(kind='box', subplots=True, layout=(3, 3), sharex=False, sharey=False)
plt.show()

# Multiplot: Drop non-numeric columns and generate scatter matrix
cols = ['id', 'name', 'gender', 'selected']
df2 = df.drop(columns=cols)
pd.plotting.scatter_matrix(df2, alpha=0.2)
plt.show()


# ==========================================
# Program 6b: Plots using Iris Dataset
# ==========================================
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris.csv")
data = df.iloc[1:20]

# Scatter plot
data.plot.scatter('sepal.length', 'sepal.width')
plt.show()

# Histogram by group
data.hist(column='variety', by='variety')
plt.show()

# Boxplot grouped by variety
data.boxplot(column='sepal.length', by='variety')
plt.show()
