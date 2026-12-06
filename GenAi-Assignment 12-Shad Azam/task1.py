# Task 1: Relational Plot

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('./student_depression_dataset.csv')



sns.relplot(data=df, x='Age', y='Academic Pressure',hue='Gender')
plt.show()

plt.figure(figsize=(10,10))
sns.scatterplot(data=df, x='Age', y='Academic Pressure',hue='Gender')
plt.show()
