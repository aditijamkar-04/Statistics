
"""
Statistics Practice
Source notebook: 14. Hypothesis, KS test, Chi, Permutation, Proportional_sampling.ipynb

Topic: KS Test and Distribution Comparison
Date: 18th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import math

from scipy import stats
from scipy.stats import ks_2samp


"""1. Kolmogorov-Smirnov Test

There are two types of KS Tests:

1. One-Sample KS Test
2. Two-Sample KS Test

One-Sample KS Test:

- We have a single random variable.
- It compares a sample with a theoretical distribution.
- It is commonly used to check whether data follows
  a specified distribution.
- It compares ECDF and theoretical CDF.

Two-Sample KS Test:

- We have two random variables or samples.
- It checks whether both samples come from
  the same distribution.
- It compares ECDF1 and ECDF2.

Syntax:

One-Sample:
stats.kstest(data, "norm")

Two-Sample:
ks_2samp(data1, data2)
"""


"""2. Two-Sample KS Test - Example

Let:

data1 = [10, 20, 30]

data2 = [20, 30, 40]

We calculate the ECDF of both samples.

However, comparing ECDF values only at each
sample's own observations can give an incorrect result.

Correct approach:

1. Combine both samples.
2. Sort the combined observations.
3. Calculate both ECDFs at every unique combined value.
4. Calculate the absolute difference.
5. Find the maximum absolute difference.

Test Statistic:

D(n,m) = max |ECDF1(x) - ECDF2(x)|

H0:
Both samples come from the same distribution.

H1:
Both samples come from different distributions.
"""


"""3. Combined Sample Example"""

data1 = np.array([10, 20, 30])

data2 = np.array([20, 30, 40])

combined_data = np.concatenate((data1, data2))

unique_combined_data = np.unique(combined_data)

print("Combined Data:", combined_data)

print("Unique Combined Data:", unique_combined_data)


"""4. Calculate ECDF1 and ECDF2

For every unique value in the combined sample,
calculate the proportion of observations
less than or equal to that value.
"""

ecdf1 = np.array([
    np.sum(data1 <= x) / len(data1)
    for x in unique_combined_data
])

ecdf2 = np.array([
    np.sum(data2 <= x) / len(data2)
    for x in unique_combined_data
])

ecdf_comparison = pd.DataFrame({
    "Data": unique_combined_data,
    "ECDF1": ecdf1,
    "ECDF2": ecdf2
})

print(ecdf_comparison)


"""5. Calculate KS Statistic"""

difference = np.abs(ecdf1 - ecdf2)

ks_statistic = np.max(difference)

print("KS Statistic:", ks_statistic)


"""6. Critical Value for Two-Sample KS Test

For alpha = 0.05:

Critical Value = 1.358 * sqrt((n + m) / (n * m))

Where:

n = Number of observations in sample 1

m = Number of observations in sample 2

Decision:

If KS Statistic > Critical Value:
Reject H0.

Otherwise:
Fail to reject H0.

This is an approximate critical-value formula
for the two-sample KS test at 5% significance.
"""


def two_sample_kstest(sample1, sample2):

    sorted_sample1 = np.sort(sample1)

    sorted_sample2 = np.sort(sample2)

    n = len(sorted_sample1)

    m = len(sorted_sample2)

    if n == 0 or m == 0:
        raise ValueError("Both samples must contain observations.")

    combined_sample = np.concatenate(
        (sorted_sample1, sorted_sample2)
    )

    unique_combined_sample = np.unique(combined_sample)

    cf1 = np.searchsorted(
        sorted_sample1,
        unique_combined_sample,
        side="right"
    )

    cf2 = np.searchsorted(
        sorted_sample2,
        unique_combined_sample,
        side="right"
    )

    ecdf1 = cf1 / n

    ecdf2 = cf2 / m

    difference = np.abs(ecdf1 - ecdf2)

    sup_diff = np.max(difference)

    cv = 1.358 * math.sqrt((n + m) / (n * m))

    print("KS Statistic:", sup_diff)

    print("Critical Value:", cv)

    if sup_diff > cv:
        print("Reject H0")
        print("Both samples have different distributions.")
    else:
        print("Fail to reject H0")
        print("Insufficient evidence that distributions differ.")

    return sup_diff


"""7. Generate Normally Distributed Samples"""

data1 = np.random.normal(0, 1, 500)

data2 = np.random.normal(0, 1, 500)

print("Sample 1:", data1)

print("Sample 2:", data2)


"""8. Perform Two-Sample KS Test Using SciPy"""

ks_result = ks_2samp(data1, data2)

print("KS Statistic:", ks_result.statistic)

print("P-value:", ks_result.pvalue)

alpha = 0.05

if ks_result.pvalue <= alpha:
    print("Reject H0")
    print("There is evidence of different distributions.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of different distributions.")


"""9. Custom Two-Sample KS Test"""

sample1 = np.random.normal(0, 1, 500)

sample2 = np.random.uniform(0, 1, 500)

two_sample_kstest(sample1, sample2)


"""10. NumPy Unique Function"""

arr = np.array([10, 20, 30, 20, 30, 40])

unique_values = np.unique(arr)

print("Original Array:", arr)

print("Unique Values:", unique_values)


"""11. Laptop Price Dataset

Load the laptop dataset and inspect its columns.
"""

df = pd.read_csv("Datasets/laptop_data.csv")

print(df)

print(df.columns)


"""12. One-Sample KS Test on Laptop Price

The original notebook uses:

stats.kstest(df["Price"], "norm")

Important:

"norm" represents the standard normal distribution.

Standard Normal Distribution:

Mean = 0

Standard Deviation = 1

Laptop prices are not necessarily distributed
with mean 0 and standard deviation 1.

Therefore, this test does not automatically check
whether laptop prices follow a fitted normal distribution.
"""


price = df["Price"].dropna()

ks_price_result = stats.kstest(price, "norm")

print("KS Statistic:", ks_price_result.statistic)

print("P-value:", ks_price_result.pvalue)


"""13. Laptop Price Distribution"""

sns.histplot(
    price,
    kde=True
)

plt.title("Laptop Price Distribution")

plt.xlabel("Price")

plt.ylabel("Frequency")

plt.show()


"""14. Log Transformation

Log transformation is used to reduce right skewness
in positively skewed data.

It can make a distribution more symmetric,
but it does not guarantee a normal distribution.

Log transformation requires positive values.
"""

log_price = np.log(price[price > 0])

sns.histplot(
    log_price,
    kde=True
)

plt.title("Log Transformed Laptop Price")

plt.xlabel("Log Price")

plt.ylabel("Frequency")

plt.show()


"""15. KS Test on Log-Transformed Price

The original notebook uses:

stats.kstest(log_price, "norm")

This compares log-transformed prices with
the standard normal distribution.

It does not automatically estimate the mean
and standard deviation of log_price.

If normal distribution parameters are estimated
from the same data, the standard KS p-value
is not valid for that fitted-normality test.

An appropriate normality test should be used
when testing a fitted normal distribution.
"""


ks_log_price_result = stats.kstest(
    log_price,
    "norm"
)

print("KS Statistic:", ks_log_price_result.statistic)

print("P-value:", ks_log_price_result.pvalue)
