
"""
Statistics Practice
Source notebook: 5. EDA, Bivariate, Univariate Analysis.ipynb

Topic: Performance and Experience Analysis
Date: 28th October 2026

Performance Score Analysis:
- Check the distribution of Performance_Score.
- Calculate skewness and kurtosis.
- Use Q-Q plot to compare the distribution with
  a theoretical normal distribution.

Categorical Analysis:
- Convert numerical values into categories.
- Analyze the distribution of each category.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import scipy.stats as stats
import matplotlib.pyplot as plt


"""
Load statistics practice dataset.
"""

df = pd.read_csv("Datasets/statistics_practice.csv")


"""
Display dataset columns.
"""

print(df.columns)


"""
Check Height_cm column and drop it.
"""

df.drop(columns=["Height_cm"], inplace=True)


"""
Display columns after dropping Height_cm.
"""

print(df.columns)


"""
Check Performance_Score data type.
"""

print(df["Performance_Score"].dtype)


"""
Check Performance Score distribution.

Original notebook uses sns.distplot().
"""

sns.histplot(df["Performance_Score"], kde=True)
plt.show()


"""
Calculate Performance Score skewness.
"""

print(stats.skew(df["Performance_Score"]))


"""
Calculate Performance Score kurtosis.
"""

print(stats.kurtosis(df["Performance_Score"]))


"""
Generate Q-Q plot for Performance Score.
"""

stats.probplot(
    df["Performance_Score"],
    dist="norm",
    plot=plt
)

plt.show()


"""
Original notebook contains an incomplete Gaussian_CDF function.
"""

def Gaussian_CDF(data):
    pass


"""
Original notebook contains an incomplete empirical_properties_GD function.
"""

def empirical_properties_GD(data):
    pass


"""
Find minimum Performance Score.
"""

print(min(df["Performance_Score"]))


"""
Find maximum Performance Score.
"""

print(max(df["Performance_Score"]))


"""
Convert Performance Score into categories.
"""

def performace_cat(x):
    if x > 50 and x <= 65:
        return "low"

    elif x > 65 and x <= 80:
        return "average"

    else:
        return "high"


"""
Create Performance category column.
"""

df["per_cat"] = df["Performance_Score"].apply(performace_cat)

print(df["per_cat"].value_counts())


"""
Plot Performance category distribution.
"""

df["per_cat"].value_counts().plot(kind="bar")
plt.show()


"""
Filter records having high Performance Score.
"""

high_score = df[df["per_cat"] == "high"]


"""
Calculate average Salary of high-score employees.
"""

print(np.mean(high_score["Salary"]))


"""
Calculate average Performance Score of high-score employees.
"""

print(np.mean(high_score["Performance_Score"]))


"""
Display dataset columns.
"""

print(df.columns)


"""
Plot Salary distribution based on Salary categories.

Original notebook uses sns.distplot().
"""

sns.FacetGrid(
    df,
    hue="sal_cat",
    height=4
).map(
    sns.histplot,
    "Salary",
    kde=True
).add_legend()

plt.show()


"""
Display dataset columns.
"""

print(df.columns)


"""
Display Experience Years distribution.
"""

sns.histplot(df["Experience_Years"], kde=True)
plt.show()


"""
Count values in Experience_Years.
"""

print(df["Experience_Years"].value_counts())


"""
Find minimum Experience Years.
"""

print(min(df["Experience_Years"]))


"""
Find maximum Experience Years.
"""

print(max(df["Experience_Years"]))


"""
Display unique Experience Years values.
"""

print(df["Experience_Years"].unique())


"""
Display final dataset columns.
"""

print(df.columns)
