
"""
Statistics Practice
Source notebook: 9. EDA.ipynb

Topic: Radius Mean, CLT and Outlier Analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


df = pd.read_csv("Datasets/breast-cancer.csv")

df.drop(columns=["id"], inplace=True)


"""Radius Mean Analysis"""

df.columns

df["radius_mean"].unique()

sns.histplot(df["radius_mean"], kde=True)
plt.show()

stats.skew(df["radius_mean"])

stats.kurtosis(df["radius_mean"])

stats.probplot(df["radius_mean"], dist="norm", plot=plt)
plt.show()


"""Central Limit Theorem (CLT)"""

def CLT(data, no_of_samples, sample_size):
    result = []

    for i in range(no_of_samples):
        samples = np.random.choice(data, size=sample_size, replace=True)
        result.append(np.mean(samples))

    return np.array(result)


data = df["radius_mean"]

no_of_samples = 1000

sample_size = 30
res1 = CLT(data, no_of_samples, sample_size)

sample_size = 40
res2 = CLT(data, no_of_samples, sample_size)

sample_size = 50
res3 = CLT(data, no_of_samples, sample_size)

sample_size = 100
res4 = CLT(data, no_of_samples, sample_size)


"""Distribution of Sample Means"""

sns.histplot(res1, kde=True)
plt.show()

sns.histplot(res2, kde=True)
plt.show()

sns.histplot(res3, kde=True)
plt.show()

sns.histplot(res4, kde=True)
plt.show()


"""Statistical Analysis of Sample Means"""

stats.skew(res3)

stats.kurtosis(res3)


"""Incomplete Functions from Original Notebook"""

def Gaussian_cdf(data):
    pass


def empirical_properties_GD(data, k):
    pass


def chebyshevs_inequality(data, k):
    pass


"""Boxplot Analysis"""

df.columns

sns.boxplot(x=df["diagnosis"], y=df["radius_mean"], data=df)
plt.show()

sns.boxplot(x=df["radius_mean"])
plt.show()


"""Outlier Handling using IQR"""

def outlier_handling(data):
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)

    IQR = Q3 - Q1

    LL = Q1 - 1.5 * IQR
    UL = Q3 + 1.5 * IQR

    return LL, UL


LL, UL = outlier_handling(df["radius_mean"])

LL

UL

df[df["radius_mean"] > UL].shape[0]
