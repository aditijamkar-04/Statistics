
"""
Statistics Practice
Source notebook: 13. Emperical Bootstrapinng,Hypothesis.ipynb

Topic: Kolmogorov-Smirnov Test
Date: 17th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy import stats
import math


"""1. Kolmogorov-Smirnov Test

Kolmogorov-Smirnov (KS) Test is a non-parametric
statistical test.

It is used to compare probability distributions.

There are two types:

1. One-Sample KS Test
2. Two-Sample KS Test

One-Sample KS Test:

It compares a sample distribution with a specified
theoretical probability distribution.

Example:
Checking whether sample data follows a standard
normal distribution.

Two-Sample KS Test:

It compares the distributions of two independent samples.

Example:
Checking whether two groups of students have
similar height distributions.
"""


"""2. KS Test Statistic

The KS statistic measures the maximum absolute
difference between two cumulative distribution functions.

Two-Sample KS Statistic:

D(n,m) = sup |F1,n(x) - F2,m(x)|

Where:

F1,n(x) = Empirical CDF of sample 1

F2,m(x) = Empirical CDF of sample 2

n = Number of observations in sample 1

m = Number of observations in sample 2

sup = Supremum, or the maximum difference
across all values of x.
"""


"""3. Hypotheses in Two-Sample KS Test

H0:

Both samples come from the same continuous distribution.

H1:

Both samples come from different distributions.

Decision:

If p-value <= significance level:
Reject H0.

If p-value > significance level:
Fail to reject H0.
"""


"""4. Critical Value for Two-Sample KS Test

For a significance level of 5%, an approximate
critical value is:

D critical = 1.358 * sqrt((n + m) / (n * m))

Where:

n = Sample size of first group

m = Sample size of second group

Decision:

If D statistic > D critical:
Reject H0.

Otherwise:
Fail to reject H0.

Note:

This is an approximate critical-value formula
for the two-sample KS test at alpha = 0.05.

For practical analysis, scipy.stats.ks_2samp()
can calculate the test statistic and p-value directly.
"""


"""5. Generate Sample Data"""

sample1 = np.random.normal(
    loc=0,
    scale=1,
    size=100
)

sample2 = np.random.normal(
    loc=0,
    scale=1,
    size=100
)


"""6. Perform Two-Sample KS Test"""

ks_result = stats.ks_2samp(
    sample1,
    sample2
)

print("KS Statistic:", ks_result.statistic)

print("P-value:", ks_result.pvalue)

alpha = 0.05

if ks_result.pvalue <= alpha:
    print("Reject H0")
    print("There is evidence that the distributions differ.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of a distribution difference.")


"""7. Gaussian CDF

CDF stands for Cumulative Distribution Function.

It calculates the probability that a random variable
is less than or equal to a given value.

For a normal distribution:

CDF(x) = P(X <= x)

The following function calculates the Gaussian CDF
using the sample mean and standard deviation.
"""


def Gaussian_CDF(x, mean, sd):

    z = (x - mean) / (sd * np.sqrt(2))

    return 0.5 * (1 + math.erf(z))


"""8. Empirical CDF

Empirical CDF is calculated directly from sample data.

It represents the proportion of observations
less than or equal to a given value.

Steps:

1. Sort the sample data.

2. Calculate the cumulative probability.

3. Plot the sorted observations against
   their cumulative probabilities.
"""


def Empirical_CDF(data):

    sorted_data = np.sort(data)

    n = len(sorted_data)

    y = np.arange(1, n + 1) / n

    return sorted_data, y


"""9. Plot Empirical CDF and Gaussian CDF"""

data = np.random.normal(
    loc=50,
    scale=10,
    size=1000
)

mean = np.mean(data)

sd = np.std(data, ddof=1)

sorted_data, empirical_cdf = Empirical_CDF(data)

gaussian_cdf = Gaussian_CDF(
    sorted_data,
    mean,
    sd
)

plt.figure(figsize=(10, 6))

plt.plot(
    sorted_data,
    empirical_cdf,
    label="Empirical CDF"
)

plt.plot(
    sorted_data,
    gaussian_cdf,
    label="Gaussian CDF"
)

plt.xlabel("Values")

plt.ylabel("Cumulative Probability")

plt.title("Empirical CDF vs Gaussian CDF")

plt.legend()

plt.grid()

plt.show()


"""10. One-Sample KS Test

One-Sample KS Test compares the sample distribution
with a specified theoretical distribution.

Example:

H0: The sample follows a standard normal distribution.

H1: The sample does not follow a standard normal distribution.

Important:

stats.kstest(data, "norm") compares the sample against
the standard normal distribution:

Mean = 0

Standard Deviation = 1

It does not automatically estimate the mean and
standard deviation from the sample.
"""


"""11. Perform One-Sample KS Test"""

data = np.random.normal(
    loc=0,
    scale=1,
    size=100
)

ks_result = stats.kstest(
    data,
    "norm"
)

print("KS Statistic:", ks_result.statistic)

print("P-value:", ks_result.pvalue)

if ks_result.pvalue <= 0.05:
    print("Reject H0")
    print("The sample differs significantly from standard normal.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence against standard normality.")


"""12. Important Statistical Note

If we estimate the normal distribution's mean and
standard deviation using the same sample, the standard
one-sample KS p-value is not valid.

For testing normality when parameters are estimated,
we can use methods such as:

1. Anderson-Darling Test
2. Shapiro-Wilk Test
3. D'Agostino-Pearson Normality Test
4. Lilliefors Test

The Anderson-Darling test is available in SciPy.
"""


"""13. Anderson-Darling Normality Test"""

data = np.random.normal(
    loc=50,
    scale=10,
    size=100
)

ad_result = stats.anderson(
    data,
    dist="norm"
)

print("Anderson-Darling Statistic:", ad_result.statistic)

print("Critical Values:", ad_result.critical_values)

print("Significance Levels:", ad_result.significance_level)


"""14. Important KS Test Points

1. KS Test is a non-parametric test.

2. One-Sample KS Test compares a sample with
   a specified theoretical distribution.

3. Two-Sample KS Test compares two sample distributions.

4. KS Test uses cumulative distribution functions.

5. KS statistic measures the maximum absolute
   difference between CDFs.

6. The standard KS test assumes continuous distributions.

7. For normality testing with estimated parameters,
   use an appropriate normality test instead of
   the standard one-sample KS p-value.
"""
