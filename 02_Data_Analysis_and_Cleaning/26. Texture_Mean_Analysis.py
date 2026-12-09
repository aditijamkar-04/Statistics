
"""
Statistics Practice
Source notebook: 9. EDA.ipynb

Topic: Texture Mean Analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


df = pd.read_csv("Datasets/breast-cancer.csv")

df.drop(columns=["id"], inplace=True)


"""Texture Mean Distribution"""

sns.histplot(df["texture_mean"], kde=True)
plt.show()

stats.skew(df["texture_mean"])

stats.kurtosis(df["texture_mean"])


"""Log Transformation"""

log_data = np.log(df["texture_mean"])

sns.histplot(log_data, kde=True)
plt.show()

stats.probplot(log_data, dist="norm", plot=plt)
plt.show()


"""Incomplete Functions from Original Notebook"""

def Gaussian_cdf(data):
    pass


def empirical_properties_GD(data, k):
    pass


"""Boxplot Analysis"""

df.columns

sns.boxplot(x=df["diagnosis"], y=df["texture_mean"], data=df)
plt.show()

sns.boxplot(x=df["texture_mean"])
plt.show()


"""Outlier Analysis"""

LL1, UL1 = outlier_handling(df["texture_mean"])

LL1

UL1

df[df["texture_mean"] > UL1].shape[0]


"""Bivariate Analysis: Texture Mean vs Radius Mean"""

sns.set_style("whitegrid")

sns.FacetGrid(
    df,
    hue="diagnosis",
    height=4
).map(
    plt.scatter,
    "texture_mean",
    "radius_mean"
).add_legend()

plt.show()


"""Observations from Original Notebook"""

"""
If (texture_mean >= 9 and texture_mean < 34)
and (radius_mean >= 2 and radius_mean <= 14):
    Diagnosis -> B

If (texture_mean >= 10 and texture_mean < 33)
and (radius_mean >= 15 and radius_mean <= 25):
    Diagnosis -> M

In most cases, as texture_mean increases,
radius_mean also increases.
"""
