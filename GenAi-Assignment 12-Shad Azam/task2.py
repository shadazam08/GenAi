# Task 2: Line Plot as Scatter & Facet

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('./student_depression_dataset.csv')

# 1. Create a line plot using sns.lineplot()
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Age", y="Academic Pressure", hue="Gender")
plt.show()

# 2. Convert the same relationship into a scatter-style line plot
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Age", y="Academic Pressure", hue="Gender", marker='o')
plt.show()

# 3. Use faceting (col or row) to split the plot based on a categorical column
g=sns.relplot(data=df, x="Age",  y="Academic Pressure", col="Gender", kind="line")
plt.show()
