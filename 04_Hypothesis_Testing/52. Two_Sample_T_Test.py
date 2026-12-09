
"""
Statistics Practice
Topic: Two-Sample T-Test (Welch's T-Test)
Source notebook: 17. T-Test, AD test
Date: 26th November 2026

TWO-SAMPLE T-TEST

A two-sample T-test is used to determine whether there is
a significant difference between the means of two independent
groups.

Hypothesis:

H0: There is no significant difference between the means
    of the two groups.

H1: There is a significant difference between the means
    of the two groups.

Test Statistic:

t = (x1_bar - x2_bar) /
    sqrt((sd1**2 / n1) + (sd2**2 / n2))

Where:
- x1_bar = Mean of sample 1
- x2_bar = Mean of sample 2
- sd1 = Sample standard deviation of group 1
- sd2 = Sample standard deviation of group 2
- n1 = Sample size of group 1
- n2 = Sample size of group 2

Satterthwaite Formula:

dof = ((sd1**2/n1 + sd2**2/n2)**2) /
      (((sd1**2/n1)**2/(n1-1)) +
       ((sd2**2/n2)**2/(n2-1)))

This formula calculates approximate degrees of freedom
for Welch's two-sample T-test.

Decision:
- If abs(t_statistic) > critical_value, reject H0.
- Otherwise, fail to reject H0.

Note:
Welch's T-test does not assume equal population variances.
It is a useful alternative to the pooled two-sample T-test.
"""

import numpy as np
import pandas as pd
from scipy.stats import t


def Two_sample_T_Test(sample1_data, sample2_data, sig_level=0.05):

    n1 = len(sample1_data)
    n2 = len(sample2_data)

    if n1 < 2 or n2 < 2:
        raise ValueError("Each sample must contain at least 2 observations.")

    x1_bar = np.mean(sample1_data)
    x2_bar = np.mean(sample2_data)

    print("Mean of sample 1:", x1_bar)
    print("Mean of sample 2:", x2_bar)

    sd1 = np.std(sample1_data, ddof=1)
    sd2 = np.std(sample2_data, ddof=1)

    print("SD of sample 1:", sd1)
    print("SD of sample 2:", sd2)

    if sd1 == 0 and sd2 == 0:
        raise ValueError("Both samples have zero variance.")

    # Welch's T-statistic.
    T_stats = (
        (x1_bar - x2_bar) /
        np.sqrt((sd1**2 / n1) + (sd2**2 / n2))
    )

    print("T statistics:", T_stats)

    # Satterthwaite degrees of freedom.
    numerator = ((sd1**2 / n1) + (sd2**2 / n2))**2

    denominator = (
        ((sd1**2 / n1)**2 / (n1 - 1)) +
        ((sd2**2 / n2)**2 / (n2 - 1))
    )

    dof = numerator / denominator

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
            "the means of sample 1 and sample 2."
        )
    else:
        print("Fail to reject H0.")
        print(
            "There is insufficient evidence of a significant "
            "difference between the two sample means."
        )


"""
IRIS DATASET EXAMPLE

We compare sepal_length between two species:

1. Setosa
2. Versicolor

Random samples of size 30 are selected independently
from both groups.
"""

df = pd.read_csv("Datasets/iris.csv")

population1 = df[df["species"] == "Setosa"]["sepal_length"]

population2 = df[df["species"] == "Versicolor"]["sepal_length"]

sample1_data = np.random.choice(
    population1,
    size=30,
    replace=True
)

sample2_data = np.random.choice(
    population2,
    size=30,
    replace=True
)

sig_level = 0.05

Two_sample_T_Test(
    sample1_data,
    sample2_data,
    sig_level
)
