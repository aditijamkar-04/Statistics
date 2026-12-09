
"""
Statistics Practice
Topic: Anderson-Darling (AD) Test
Source notebook: 17. T-Test, AD test
Date: 27th November 2026

ANDERSON-DARLING TEST

The Anderson-Darling test is used to determine whether
a dataset follows a particular probability distribution.

It can test distributions such as:
- Normal (Gaussian)
- Exponential
- Logistic

In this notebook, we use it to check normality.

Hypothesis:

H0: Data follows a normal distribution.

H1: Data does not follow a normal distribution.

STEPS:

1. Sort the data in ascending order.

2. Calculate mean and standard deviation.

3. Calculate Z-score:

   z = (x - mean) / sd

4. Calculate Standard Normal Distribution CDF:

   F(x) = 0.5 * (1 + erf(z / sqrt(2)))

5. Calculate Anderson-Darling statistic:

   A² = -n - (1/n) * sum(
       (2i - 1) * [ln(F(xi)) + ln(1 - F(xn-i+1))]
   )

   Where:
   - n = Number of observations
   - i = Rank of observation
   - F(xi) = CDF value

6. Compare the statistic with the critical value.

Important:
The manual implementation below uses estimated mean and
standard deviation. Therefore, the critical values must
account for parameter estimation.

The standard Anderson-Darling critical values depend on
the chosen distribution and significance level.
"""


import math
import numpy as np
from scipy.stats import anderson


def compute_mean(data):

    total = 0

    for x in data:
        total += x

    mean = total / len(data)

    return mean


def compute_sd(data):

    total = 0

    mean = compute_mean(data)

    for x in data:
        total += (x - mean) ** 2

    # Population standard deviation, as in the original notebook.
    sd = math.sqrt(total / len(data))

    return sd


def sorting_data(data):

    data = list(data)

    for i in range(len(data)):

        for j in range(i + 1, len(data)):

            if data[i] > data[j]:

                tmp = data[i]

                data[i] = data[j]

                data[j] = tmp

    return data


def Gaussian_CDF(z):

    F = 0.5 * (1 + math.erf(z / math.sqrt(2)))

    return F


def compute_cdf(data, mean, sd):

    data = sorting_data(data)

    cdf_lst = []

    for x in data:

        z = (x - mean) / sd

        F = Gaussian_CDF(z)

        cdf_lst.append(F)

    return cdf_lst


def compute_Test_Statistics(data, cdf_lst):

    n = len(data)

    total = 0

    for i in range(n):

        F1 = cdf_lst[i]

        F2 = 1 - cdf_lst[n - i - 1]

        # Prevent log(0) due to floating-point precision.
        F1 = max(F1, 1e-15)
        F2 = max(F2, 1e-15)

        log_F1 = math.log(F1)

        log_F2 = math.log(F2)

        term = 2 * (i + 1) - 1

        total += term * (log_F1 + log_F2)

    A_square = -n - (total / n)

    print("Anderson-Darling Test Statistic:", A_square)

    return A_square


"""
MANUAL IMPLEMENTATION EXAMPLE

Original dataset:
[15, 10, 12, 14, 16, 19, 17, 18, 20, 13]

The data is sorted before calculating the CDF values
and Anderson-Darling statistic.

Note:
The original notebook's critical-value table is not used
for the final decision here because the manual statistic
requires correctly adjusted critical values when mean and
standard deviation are estimated from the same sample.
"""


def main_calling_function():

    data = [15, 10, 12, 14, 16, 19, 17, 18, 20, 13]

    mean = compute_mean(data)

    sd = compute_sd(data)

    if sd == 0:
        raise ValueError("Standard deviation cannot be zero.")

    print("Original data:", data)

    print("Mean:", mean)

    print("Standard deviation:", sd)

    sorted_data = sorting_data(data)

    print("Sorted data:", sorted_data)

    cdf_values = compute_cdf(sorted_data, mean, sd)

    print("CDF values:", cdf_values)

    test_statistic = compute_Test_Statistics(
        sorted_data,
        cdf_values
    )

    print("Manual AD statistic:", test_statistic)


main_calling_function()


"""
SCIPY IMPLEMENTATION

SciPy provides the anderson() function to perform
the Anderson-Darling goodness-of-fit test.

Syntax:

anderson(data, dist="norm")

dist="norm" checks whether the data follows a
normal distribution.

The result contains:
- statistic
- critical_values
- significance_level

Decision:
- If statistic > critical value, reject H0.
- Otherwise, fail to reject H0.

Use the significance level corresponding to the
critical value being compared.
"""


data = [15, 10, 12, 14, 16, 19, 17, 18, 20, 13]

result = anderson(data, dist="norm")

print("\nSciPy Anderson-Darling Test")

print("Test Statistic:", result.statistic)

print("Critical Values:", result.critical_values)

print("Significance Levels:", result.significance_level)

for critical_value, significance_level in zip(
    result.critical_values,
    result.significance_level
):

    print(
        f"\nSignificance Level: {significance_level}%"
    )

    print("Critical Value:", critical_value)

    if result.statistic > critical_value:

        print("Reject H0: Data does not follow a normal distribution.")

    else:

        print("Fail to reject H0: Insufficient evidence against normality.")
