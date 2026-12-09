
"""
Statistics Practice
Source notebook: 9. EDA.ipynb

Topic: Perimeter Mean and Bivariate Analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("Datasets/breast-cancer.csv")

df.drop(columns=["id"], inplace=True)


"""Perimeter Mean Distribution"""

sns.histplot(df["perimeter_mean"], kde=True)
plt.show()


"""Boxplot Analysis"""

sns.boxplot(
    x=df["diagnosis"],
    y=df["perimeter_mean"],
    data=df
)
plt.show()

sns.boxplot(x=df["perimeter_mean"])
plt.show()


"""Outlier Analysis"""

def outlier_handling(data):
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)

    IQR = Q3 - Q1

    LL = Q1 - 1.5 * IQR
    UL = Q3 + 1.5 * IQR

    return LL, UL


LL2, UL2 = outlier_handling(df["perimeter_mean"])

LL2

UL2

df[df["perimeter_mean"] > UL2].shape[0]


"""Pair Plot Analysis"""

ddf = df[
    [
        "diagnosis",
        "radius_mean",
        "texture_mean",
        "perimeter_mean"
    ]
]

sns.pairplot(ddf, hue="diagnosis")
plt.show()


"""Bivariate Analysis: Radius Mean vs Perimeter Mean"""

sns.set_style("whitegrid")

sns.FacetGrid(
    df,
    hue="diagnosis",
    height=4
).map(
    plt.scatter,
    "radius_mean",
    "perimeter_mean"
).add_legend()

plt.show()
