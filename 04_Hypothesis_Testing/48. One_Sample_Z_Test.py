
"""
Statistics Practice
Source notebook: 16. Z-test.ipynb

Topic: One-Sample Z-Test
Date: 24th November 2026
"""


"""1. Hypothesis Testing

Hypothesis Testing methods:

1. Permutation Test
2. KS Test
3. Chi-Square Test
4. ANOVA Test
5. Z-Test

Z-Test is a statistical test used to determine whether
there is a significant difference between a sample mean
and a hypothesized population mean.

Important assumptions:

1. Population standard deviation is known.
2. Observations are independent.
3. The population is normally distributed, or the sample
   size is sufficiently large.
"""


"""2. Hypothesis

Let:

Sample Mean = x_bar

Population Mean = mu

Null Hypothesis (H0):

Sample population mean is equal to the hypothesized
population mean.

H0: mu = mu0

Alternative Hypothesis (H1):

The population mean is different from the hypothesized
population mean.

H1: mu != mu0

Three types of Z-Tests:

1. Two-Tailed Test
2. Left-Tailed Test
3. Right-Tailed Test
"""


"""3. Types of Z-Test

Two-Tailed Test:

H1: mu != mu0

Used when we want to check whether the population mean
is either greater than or less than the hypothesized mean.

Left-Tailed Test:

H1: mu < mu0

Used when we want to check whether the population mean
is significantly smaller.

Right-Tailed Test:

H1: mu > mu0

Used when we want to check whether the population mean
is significantly greater.
"""


"""4. Z-Test Formula

Standard Error:

SE = Population SD / sqrt(n)

Z-statistic:

Z = (Sample Mean - Population Mean) / SE

Where:

Sample Mean = x_bar

Population Mean = mu0

Population SD = sigma

Sample Size = n

Standard Error = SE
"""


import numpy as np

import pandas as pd

import math

from scipy.stats import norm


def one_sample_Ztest(
    data,
    population_mean,
    population_sd,
    sig_level,
    alternative="two-sided"
):

    if len(data) == 0:
        raise ValueError("Sample data cannot be empty.")

    if not np.all(np.isfinite(data)):
        raise ValueError("Sample data must contain finite values.")

    if population_sd <= 0 or not np.isfinite(population_sd):
        raise ValueError("Population standard deviation must be positive and finite.")

    if not np.isfinite(population_mean):
        raise ValueError("Population mean must be finite.")

    if not 0 < sig_level < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    if alternative not in ["two-sided", "less", "greater"]:
        raise ValueError("Use two-sided, less, or greater.")


    """Step 1: Calculate Sample Mean"""

    n = len(data)

    total = 0

    sample_mean = 0

    for value in data:

        total += value

    sample_mean = total / n

    print("Sample Mean:", sample_mean)


    """Step 2: Calculate Standard Error"""

    SE = population_sd / math.sqrt(n)

    print("Standard Error:", SE)


    """Step 3: Calculate Z-statistic"""

    Z_statistics = (
        sample_mean - population_mean
    ) / SE

    print("Z-statistic:", Z_statistics)


    """Step 4: Calculate Critical Value and P-value"""

    if alternative == "two-sided":

        critical_value = norm.ppf(1 - sig_level / 2)

        p_value = 2 * norm.sf(abs(Z_statistics))

        reject_h0 = abs(Z_statistics) > critical_value

    elif alternative == "less":

        critical_value = norm.ppf(sig_level)

        p_value = norm.cdf(Z_statistics)

        reject_h0 = Z_statistics < critical_value

    else:

        critical_value = norm.ppf(1 - sig_level)

        p_value = norm.sf(Z_statistics)

        reject_h0 = Z_statistics > critical_value

    print("Critical Value:", critical_value)

    print("P-value:", p_value)


    """Step 5: Statistical Decision"""

    if reject_h0:

        print("Reject H0")

        print(
            "There is significant evidence against the population mean claim."
        )

    else:

        print("Fail to reject H0")

        print(
            "There is insufficient evidence against the population mean claim."
        )

    return sample_mean, Z_statistics, p_value


"""5. Random Population Example"""

population = np.random.randint(
    1,
    5000,
    1000
)

sample_data = np.random.choice(
    population,
    size=500,
    replace=True
)

population_mean = 2515.868

population_sd = 1426.23

sig_level = 0.05

result = one_sample_Ztest(
    sample_data,
    population_mean,
    population_sd,
    sig_level,
    alternative="two-sided"
)


"""6. Inspect Population"""

print("Population Standard Deviation:", np.std(population))

print("Population Mean:", np.mean(population))


"""7. Laptop Price Dataset Example"""

df = pd.read_csv("Datasets/laptop_data.csv")

print(df.columns)

print(df.shape)


price_population = df["Price"].dropna().to_numpy()

sample_price = np.random.choice(
    price_population,
    size=500,
    replace=True
)

population_mean_price = 59870.04

population_sd_price = 37228.90

sig_level = 0.05

result = one_sample_Ztest(
    sample_price,
    population_mean_price,
    population_sd_price,
    sig_level,
    alternative="two-sided"
)


"""8. Inspect Laptop Price Population"""

print("Mean Price:", np.mean(price_population))

print("Standard Deviation:", np.std(price_population))


"""9. Important Points

1. Z-Test compares a sample mean with a hypothesized
   population mean.

2. Population standard deviation must be known.

3. Standard Error measures the variability of the
   sample mean.

4. A two-tailed test checks for differences in both
   directions.

5. A left-tailed test checks for a smaller mean.

6. A right-tailed test checks for a greater mean.

7. P-value <= significance level:
   Reject H0.

8. P-value > significance level:
   Fail to reject H0.

9. Statistical significance does not necessarily
   indicate practical significance.
"""
