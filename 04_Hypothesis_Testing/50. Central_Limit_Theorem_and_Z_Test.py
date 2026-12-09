
"""
Statistics Practice
Source notebook: 16. Z-test.ipynb

Topic: Central Limit Theorem and Z-Test
Date: 25th November 2026
"""


"""1. Central Limit Theorem (CLT)

Central Limit Theorem states that:

When we repeatedly draw sufficiently large random
samples from a population, the distribution of
sample means approaches a normal distribution.

This happens regardless of the original population
distribution, provided the population has a finite
mean and variance and suitable sampling conditions
are satisfied.

Important Parameters:

1. Population Mean
2. Population Standard Deviation
3. Sample Size
4. Number of Samples
"""


"""2. CLT Sampling Process

Step 1:

Take a population dataset.

Step 2:

Draw a random sample from the population.

Step 3:

Calculate the sample mean.

Step 4:

Repeat the process many times.

Step 5:

Store all sample means in a list.

Step 6:

Convert the list into a NumPy array.

The resulting array contains the sampling distribution
of sample means.
"""


import numpy as np

import pandas as pd

import math

from scipy.stats import norm


"""3. CLT Function

Parameters:

sample_price = Population data used for sampling

no_of_Samples = Number of samples to generate

sample_size = Number of observations in each sample
"""


def CLT(sample_price, no_of_Samples, sample_size):

    if len(sample_price) == 0:
        raise ValueError("Population data cannot be empty.")

    if no_of_Samples <= 0 or sample_size <= 0:
        raise ValueError("Sample count and sample size must be positive.")

    mean_lst = []

    for i in range(no_of_Samples):

        samples = np.random.choice(
            sample_price,
            size=sample_size,
            replace=True
        )

        mean_lst.append(np.mean(samples))

    arr = np.array(mean_lst)

    return arr


"""4. One-Sample Z-Test on CLT Sample Means

We use the generated sample means as our sample data.

The test compares their mean with the hypothesized
population mean.

Standard Error:

SE = Population SD / sqrt(sample_size)

Z-statistic:

Z = (Sample Mean - Population Mean) / SE

Important:

The observations in the CLT array are sample means.
Their count is no_of_Samples.

The standard error of each individual sample mean
is based on sample_size.
"""


def one_sample_ztest(
    sample_CLT_value,
    population_mean_price,
    population_sd_price,
    sig_level,
    sample_size,
    alternative="two-sided"
):

    if len(sample_CLT_value) == 0:
        raise ValueError("CLT sample means cannot be empty.")

    if not np.all(np.isfinite(sample_CLT_value)):
        raise ValueError("CLT sample means must be finite.")

    if (
        not np.isfinite(population_sd_price)
        or population_sd_price <= 0
    ):
        raise ValueError("Population SD must be positive and finite.")

    if not 0 < sig_level < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    if sample_size <= 0:
        raise ValueError("Sample size must be positive.")

    if alternative not in ["two-sided", "less", "greater"]:
        raise ValueError("Use two-sided, less, or greater.")


    """Step 1: Calculate Mean of CLT Sample Means"""

    sample_mean = np.mean(sample_CLT_value)

    print("Mean of CLT Sample Means:", sample_mean)


    """Step 2: Calculate Standard Error"""

    SE = population_sd_price / math.sqrt(sample_size)

    print("Standard Error:", SE)


    """Step 3: Calculate Z-statistic"""

    Z_statistics = (
        sample_mean - population_mean_price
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

        print("There is significant evidence against H0.")

    else:

        print("Fail to reject H0")

        print("There is insufficient evidence against H0.")

    return sample_mean, Z_statistics, p_value


"""5. Load Laptop Price Dataset"""

df1 = pd.read_csv("Datasets/laptop_data.csv")

print(df1.columns)

print(df1.shape)


"""6. Extract Population Price"""

population_price = df1["Price"].dropna().to_numpy()

population_mean_price = np.mean(population_price)

population_sd_price = np.std(population_price)

print("Population Mean Price:", population_mean_price)

print("Population SD Price:", population_sd_price)


"""7. Create a Random Sample"""

sample_price = np.random.choice(
    population_price,
    size=500,
    replace=True
)


"""8. Generate CLT Sample Means"""

no_of_Samples = 1000

sample_size = 40

sig_level = 0.05

sample_CLT_value = CLT(
    sample_price,
    no_of_Samples,
    sample_size
)


"""9. Perform One-Sample Z-Test"""

result = one_sample_ztest(
    sample_CLT_value,
    population_mean_price,
    population_sd_price,
    sig_level,
    sample_size,
    alternative="two-sided"
)


"""10. Inspect CLT Results"""

print("Number of Sample Means:", len(sample_CLT_value))

print("Mean of Sample Means:", np.mean(sample_CLT_value))

print("Standard Deviation of Sample Means:", np.std(sample_CLT_value))


"""11. Important Points

1. CLT describes the sampling distribution of sample means.

2. Increasing sample size generally makes the sampling
   distribution closer to normal.

3. Each generated sample produces one sample mean.

4. no_of_Samples determines how many sample means
   are generated.

5. sample_size determines the number of observations
   in each individual sample.

6. The standard error of the sample mean is:

   Population SD / sqrt(sample_size)

7. The standard deviation of the sampling distribution
   is approximately equal to the standard error.

8. The Z-Test assumes that the population standard
   deviation is known.

9. Repeated sampling does not make dependent or
   biased samples valid.
"""
