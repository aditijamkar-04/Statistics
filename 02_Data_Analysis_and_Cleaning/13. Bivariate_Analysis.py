
"""
Statistics Practice
Source notebook: 5. EDA, Bivariate, Univariate Analysis.ipynb

Date: 27th October 2026

EDA - Exploratory Data Analysis

Bivariate Analysis:
- Performing the analysis on two columns.

1. Scatter Plot:
- It is used when we are having two numerical variables.
- It is used to find the relationship between two variables.
- Let x and y.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import scipy.stats as stats
import matplotlib.pyplot as plt


"""
Load Iris dataset.
"""

df = pd.read_csv("Datasets/iris.csv")
print(df)


"""
Display dataset columns.
"""

print(df.columns)


"""
Set Seaborn style and create a scatter plot.

X-axis: sepal_length
Y-axis: sepal_width
Hue: species
"""

sns.set_style("whitegrid")

sns.FacetGrid(
    df,
    hue="species",
    height=4
).map(
    plt.scatter,
    "sepal_length",
    "sepal_width"
).add_legend()

plt.show()
