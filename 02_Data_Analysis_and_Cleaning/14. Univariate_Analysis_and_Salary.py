
"""
Statistics Practice
Source notebook: 5. EDA, Bivariate, Univariate Analysis.ipynb

Date: 28th October 2026

Univariate Analysis:
- Checking the distribution of a single column.

df.describe():
- It only works on numerical columns.
- It returns all descriptive statistical measures
  of each column.

Distribution Plot:
- Original notebook uses sns.distplot().

Skewness:
- Measures the asymmetry of a distribution.

Kurtosis:
- Measures the tail behaviour of a distribution.

Q-Q Plot:
- Used to compare data distribution with a theoretical
  distribution.

CLT - Central Limit Theorem:
- Repeatedly draw samples from data.
- Calculate the mean of each sample.
- Store all sample means.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import scipy.stats as stats
import matplotlib.pyplot as plt
import math


"""
Load statistics practice dataset.
"""

df = pd.read_csv("Datasets/statistics_practice.csv")
print(df)


"""
Display dataset columns.
"""

print(df.columns)


"""
Check missing values.
"""

print(df.isnull().sum())


"""
Check duplicate records.
"""

print(df.duplicated().sum())


"""
Display dataset information.
"""

df.info()


"""
Display descriptive statistics.
"""

print(df.describe())


"""
Display dataset columns.
"""

print(df.columns)


"""
Check Salary distribution.

Original notebook uses sns.distplot().
"""

sns.histplot(df["Salary"], kde=True)
plt.show()


"""
Calculate Salary skewness.
"""

print(stats.skew(df["Salary"]))


"""
Calculate Salary kurtosis.
"""

print(stats.kurtosis(df["Salary"]))


"""
Generate Q-Q plot for Salary.
"""

stats.probplot(df["Salary"], dist="norm", plot=plt)
plt.show()


"""
Central Limit Theorem function.
"""

def CLT(data, no_of_samples, sample_size):
    result = []

    for i in range(no_of_samples):
        samples = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        result.append(np.mean(samples))

    return np.array(result)


"""
Generate sample means.
"""

data = df["Salary"]
no_of_samples = 1000
sample_size = 30

values = CLT(data, no_of_samples, sample_size)


"""
Gaussian CDF function.
"""

def Gaussian_CDF(data):
    result = []

    mean = np.mean(data)
    sd = np.std(data)

    for i in data:
        ans = (i - mean) / (np.sqrt(2) * sd)
        res = 0.5 * (1 + math.erf(ans))
        result.append(res)

    return np.array(result)


"""
Calculate Gaussian CDF values.
"""

data = np.sort(values)
cdf_values = Gaussian_CDF(data)


"""
Plot Salary CDF.
"""

plt.xlabel("salaray_values")
plt.ylabel("CDF values")
plt.title("salaray CDF")
plt.plot(data, cdf_values)
plt.show()


"""
Empirical properties of Gaussian Distribution.
"""

def empirical_properties_GD(data, k):
    meu = np.mean(data)
    sd = np.std(data)

    LL = meu - k * sd
    UL = meu + k * sd

    return [LL, UL]


"""
Calculate range for k = 2.
"""

rang = empirical_properties_GD(values, 2)
print(rang)


"""
Chebyshev's Inequality function.
"""

def Chebyshevs_Inequality(data, k):
    mean = np.mean(data)
    sd = np.std(data)

    LL = mean - k * sd
    UL = mean + k * sd

    percentage = (1 - 1 / k**2) * 100

    return (UL, LL), percentage


"""
Calculate Chebyshev's Inequality for k = 2.
"""

rang, per = Chebyshevs_Inequality(df["Salary"], 2)

print(rang)
print(per)


"""
Find minimum Salary.
"""

print(min(df["Salary"]))


"""
Find maximum Salary.
"""

print(max(df["Salary"]))


"""
Sort Salary values.
"""

print(np.sort(df["Salary"]))


"""
Convert Salary into categories.
"""

def convert_salary_cat(x):
    if x >= 33000 and x <= 80000:
        return "level-1"

    elif x > 80000 and x <= 150000:
        return "level-2"

    else:
        return "level-3"


"""
Create Salary category column.
"""

df["sal_cat"] = df["Salary"].apply(convert_salary_cat)

print(df["sal_cat"].value_counts())


"""
Plot Salary category distribution.
"""

df["sal_cat"].value_counts().plot(kind="bar")
plt.show()
