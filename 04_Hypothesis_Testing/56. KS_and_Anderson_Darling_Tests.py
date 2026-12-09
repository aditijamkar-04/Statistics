
"""
Statistics Practice
Topic: Kolmogorov-Smirnov Test and Anderson-Darling Test
Source notebook: 18. Hypothesis Testing

PART 1: DISTRIBUTION TESTING

Distribution tests help determine whether sample data
follows a specified probability distribution.

Two tests covered here:

1. Kolmogorov-Smirnov (KS) Test
2. Anderson-Darling (AD) Test


PART 2: KOLMOGOROV-SMIRNOV TEST

The KS test compares the empirical distribution function
of the sample with a reference cumulative distribution
function.

One-sample KS Test:

Checks whether a sample follows a specified distribution.

Hypothesis:

H0: The sample follows the specified distribution.
H1: The sample does not follow the specified distribution.

Test Statistic:

D = Maximum absolute difference between:
- Empirical CDF
- Theoretical CDF

Decision:
- p_value <= alpha: Reject H0.
- p_value > alpha: Fail to reject H0.

Important:
If normal distribution parameters such as mean and SD
are estimated from the same sample, the ordinary
one-sample KS p-value is not valid without adjustment.

For estimated normal parameters, consider a Lilliefors
test or an appropriate simulation-based procedure.


PART 3: ANDERSON-DARLING TEST

The Anderson-Darling test is a goodness-of-fit test.

It gives particular importance to differences in
the tails of a distribution.

For normality testing:

H0: Data follows a normal distribution.
H1: Data does not follow a normal distribution.

Decision:
Compare the test statistic with the critical value
for the selected significance level.

- Statistic > Critical Value: Reject H0.
- Statistic <= Critical Value: Fail to reject H0.

SciPy provides:
anderson(data, dist="norm")

The result contains:
- statistic
- critical_values
- significance_level

Important:
The critical values depend on the selected distribution
and the parameter-estimation procedure.
"""


import numpy as np
import pandas as pd

from scipy.stats import kstest, anderson


"""
DATASET LOADING

Dataset:
statistical_tests_practice_1000.csv

Column:
delivery_time_days

Business Question:
Does delivery_time_days follow a Gaussian distribution?
"""


df = pd.read_csv("Datasets/statistical_tests_practice_1000.csv")

print("Dataset columns:")

print(df.columns)

delivery_time = df["delivery_time_days"].dropna()

print("\nDelivery Time Summary:")

print(delivery_time.describe())


"""
PART 4: ONE-SAMPLE KS TEST

Example:
Check whether delivery_time_days follows a normal
distribution.

For this example, we estimate mean and standard deviation
from the data and standardize the values.

IMPORTANT:
Because parameters are estimated from the same data,
the ordinary KS p-value is not valid for a formal
normality conclusion.

This example demonstrates the KS test calculation,
not a calibrated final hypothesis decision.
"""


sample_mean = np.mean(delivery_time)

sample_sd = np.std(delivery_time, ddof=0)

if sample_sd == 0:

    raise ValueError("Standard deviation cannot be zero.")


# Standardize the delivery-time observations.
standardized_data = (
    delivery_time - sample_mean
) / sample_sd


# Compare with the standard normal distribution.
ks_result = kstest(
    standardized_data,
    "norm"
)

print("\nOne-Sample KS Test")

print("KS Statistic:", ks_result.statistic)

print("P-value:", ks_result.pvalue)

print(
    "Note: The ordinary KS p-value is not calibrated "
    "because the normal parameters were estimated from "
    "the same sample."
)


"""
PART 5: ANDERSON-DARLING TEST

Check whether delivery_time_days follows a normal
distribution.

The SciPy implementation provides critical values
for different significance levels.
"""


ad_result = anderson(
    delivery_time,
    dist="norm"
)

print("\nAnderson-Darling Test")

print("Test Statistic:", ad_result.statistic)

print("Critical Values:", ad_result.critical_values)

print("Significance Levels:", ad_result.significance_level)


# Check the 5% significance level.
sig_level = 5

index = np.where(
    ad_result.significance_level == sig_level
)[0]

if len(index) == 0:

    raise ValueError("5% critical value is not available.")

critical_value = ad_result.critical_values[index[0]]

print("\nSignificance Level:", sig_level, "%")

print("Critical Value:", critical_value)


if ad_result.statistic > critical_value:

    print("H0 is rejected.")

    print("Delivery time does not appear to follow a normal distribution.")

else:

    print("Fail to reject H0.")

    print("There is insufficient evidence against normality.")
