
"""
Statistics Practice
Topic: One-Sample T-Test
Source notebook: 17. T-Test, AD test
Date: 26th November 2026

ONE-SAMPLE T-TEST

A one-sample T-test is used to determine whether the sample
mean is significantly different from a hypothesized
population mean.

When do we use it?
- Population standard deviation is unknown.
- We use sample standard deviation to estimate variability.
- It is commonly useful for small sample sizes.

Hypothesis:

H0: There is no significant difference between the sample
    mean and the hypothesized population mean.

H1: There is a significant difference between the sample
    mean and the hypothesized population mean.

Test Statistic:

t = (sample_mean - population_mean) / (sample_sd / sqrt(n))

Where:
- sample_mean = Mean of the sample
- population_mean = Hypothesized population mean
- sample_sd = Sample standard deviation
- n = Sample size

Degrees of Freedom:

dof = n - 1

Decision:
For a two-tailed test:
- If abs(t_statistic) > critical_value, reject H0.
- Otherwise, fail to reject H0.

Note:
A T-test is not restricted to sample sizes below 30.
It is especially useful when population standard deviation
is unknown.
"""

import numpy as np
import pandas as pd
from scipy.stats import t


def one_Sample_T_Test(sample_data, population_mean, sig_level=0.05):

    sample_size = len(sample_data)

    if sample_size < 2:
        raise ValueError("Sample size must be at least 2.")

    sample_mean = np.mean(sample_data)

    # ddof=1 calculates sample standard deviation.
    sample_sd = np.std(sample_data, ddof=1)

    if sample_sd == 0:
        raise ValueError("Sample standard deviation cannot be zero.")

    print("Sample mean:", sample_mean)
    print("Sample SD:", sample_sd)

    T_stats = (
        (sample_mean - population_mean) /
        (sample_sd / np.sqrt(sample_size))
    )

    print("T statistics:", T_stats)

    dof = sample_size - 1

    print("Degree of freedom:", dof)

    # Two-tailed critical value.
    critical_value = t.ppf(1 - sig_level / 2, dof)

    print("Critical value:", critical_value)

    # Two-tailed p-value.
    p_value = 2 * t.sf(abs(T_stats), dof)

    print("P-value:", p_value)

    if abs(T_stats) > critical_value:
        print("H0 is rejected.")
        print(
            "There is a significant difference between "
            "the sample mean and population mean."
        )
    else:
        print("Fail to reject H0.")
        print(
            "There is insufficient evidence of a significant "
            "difference between the sample mean and population mean."
        )


"""
IRIS DATASET EXAMPLE

We use the sepal_length column.

The complete column is treated as the reference population
for this classroom demonstration.

A random sample of 30 observations is selected.
"""

df = pd.read_csv("Datasets/iris.csv")

print(df.columns)

population = df["sepal_length"]

population_mean = np.mean(population)

sample_data = np.random.choice(
    population,
    size=30,
    replace=True
)

sig_level = 0.05

one_Sample_T_Test(
    sample_data,
    population_mean,
    sig_level
)
