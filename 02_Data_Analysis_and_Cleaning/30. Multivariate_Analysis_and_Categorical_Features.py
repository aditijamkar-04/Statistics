
"""
Statistics Practice
Source notebook: 10.EDA.ipynb

Topic: Multivariate Analysis and Categorical Features
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


"""Dataset Loading"""

df = pd.read_csv("Datasets/insurance.csv")

df = df.drop_duplicates()


"""BMI vs Charges Analysis"""

plt.xlabel("BMI")
plt.ylabel("charges")
plt.title("BMI VS Charges")

plt.scatter(df["bmi"], df["charges"])
plt.show()


"""Multivariate Analysis"""

sns.set_style("whitegrid")

sns.FacetGrid(
    df,
    hue="sex",
    height=4
).map(
    plt.scatter,
    "bmi",
    "charges"
).add_legend()

plt.show()


"""Children Analysis"""

df.columns

df["children"].value_counts()


"""Children Category Creation"""

def child_cat(x):
    if x >= 0 and x <= 1:
        return "small fam"
    elif x == 2:
        return "middle fam"
    else:
        return "large fam"


df["children"] = df["children"].apply(child_cat)

df["children"].unique()

df["children"].value_counts().plot(kind="bar")
plt.show()


"""Smoker Analysis"""

df.columns

df["smoker"].unique()

df["smoker"].value_counts().plot(kind="bar")
plt.show()


"""Region Analysis"""

df["region"].unique()

df["region"].value_counts().plot(kind="bar")
plt.show()


"""Final Column Inspection"""

df.columns
