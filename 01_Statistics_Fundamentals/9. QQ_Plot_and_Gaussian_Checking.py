
"""
Statistics Practice
Source notebook: 3. Chebysheves, Gaussian distribution.ipynb

Topics:
1. Checking Gaussian Distribution
2. Q-Q Plot
3. Normal Distribution
4. Uniform Distribution
5. Central Limit Theorem on Laptop Dataset
6. Log Transformation

24th OCT 2026

How to check whether a distribution is Gaussian?

1. Distribution Plot
2. Skewness = 0
3. Kurtosis = 0 (Excess Kurtosis)
4. Q-Q Plot
5. KS Test
6. AD Test

Q-Q Plot (Quantile-Quantile Plot):

A Q-Q plot is used to compare the quantiles of
two distributions.

Steps:

1. Sort all the observed values in ascending order.
2. Calculate the percentiles of observed data.
3. Generate theoretical quantiles from a Gaussian
   distribution.
4. Plot theoretical quantiles against observed quantiles.

Interpretation:

If almost all points lie on a straight line,
the observed data may follow the theoretical
distribution.

If points deviate significantly from the straight
line, the distributions may be different.

Q-Q Plot is used for:

1. Checking whether a distribution is Gaussian.
2. Comparing two distributions.

Syntax:

import scipy.stats as stats

stats.probplot(data, dist="norm", plot=plt)

As sample size increases, a Q-Q plot can reveal
distribution deviations more clearly.

For small sample sizes, interpretation can be difficult.

Laptop Dataset:

We use the Price and Inches columns to study
their distributions.

We also apply the Central Limit Theorem to laptop
prices and compare population statistics with
sampling distribution statistics.

Log Transformation:

Log transformation is used to reduce right skewness
in positively skewed data.

A Q-Q plot can be used to check whether the
transformed data is approximately Gaussian.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import scipy.stats as stats
import matplotlib.pyplot as plt


data = np.random.normal(0, 1, 1000)

stats.probplot(data, dist="norm", plot=plt)

plt.title("Q-Q Plot")
plt.show()


data = np.random.normal(0, 1, 10000)

stats.probplot(data, dist="norm", plot=plt)

plt.title("Q-Q Plot")
plt.show()


data = np.random.normal(0, 1, 50)

stats.probplot(data, dist="norm", plot=plt)

plt.title("Q-Q Plot")
plt.show()


data1 = np.random.uniform(0, 1, 1000)

stats.probplot(data1, dist=stats.uniform, plot=plt)

plt.title("Q-Q Plot")
plt.show()


df = pd.read_csv("Datasets/laptop_data.csv")

df


df.columns


data2 = df["Price"]

sns.histplot(data2, kde=True)

plt.title("Laptop Price Distribution")
plt.show()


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


data2 = df["Price"]

no_of_samples = 1000
sample_size = 30

result_values = CLT(
    data2,
    no_of_samples,
    sample_size
)

result_values


sns.histplot(result_values, kde=True)

plt.title("Sampling Distribution of Laptop Prices")
plt.show()


stats.probplot(result_values, dist="norm", plot=plt)

plt.title("Q-Q Plot")
plt.show()


np.mean(data2)


np.mean(result_values)


np.std(data2)


np.std(data2) / np.sqrt(30)


log_data = np.log(df["Price"])

sns.histplot(log_data, kde=True)

plt.title("Log Transformed Laptop Price Distribution")
plt.show()


stats.probplot(log_data, dist="norm", plot=plt)

plt.title("Q-Q Plot")
plt.show()


df.columns


data3 = df["Inches"]

data3.unique()


sns.histplot(data3, kde=True)

plt.title("Laptop Inches Distribution")
plt.show()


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


data3 = df["Inches"]

no_of_samples = 1000
sample_size = 30

result_values = CLT(
    data3,
    no_of_samples,
    sample_size
)

result_values


log_data = np.log(df["Price"])

sns.histplot(log_data, kde=True)

plt.title("Log Transformed Laptop Price Distribution")
plt.show()
