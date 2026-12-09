
"""
Statistics Practice
Source notebook: 16. Z-test.ipynb

Topic: Two-Sample Z-Test
Date: 25th November 2026
"""


"""1. Two-Sample Z-Test

Two-Sample Z-Test is used to determine whether
there is a significant difference between the means
of two independent populations.

Example:

Group 1             Group 2

Sample 1            Sample 2

We compare the means of both groups.
"""


"""2. Hypothesis

Null Hypothesis (H0):

There is no significant difference between
the two population means.

H0: mu1 = mu2

Alternative Hypothesis (H1):

There is a significant difference between
the two population means.

H1: mu1 != mu2

For a two-tailed test.
"""


"""3. Z-Test Formula

Z-statistic:

Z = (x1_bar - x2_bar) /
    sqrt((sigma1^2 / n1) + (sigma2^2 / n2))

Where:

x1_bar = Mean of Sample 1

x2_bar = Mean of Sample 2

sigma1 = Population SD of Group 1

sigma2 = Population SD of Group 2

n1 = Sample Size of Group 1

n2 = Sample Size of Group 2
"""


"""4. Standard Error

SE = sqrt(
    (sigma1^2 / n1) +
    (sigma2^2 / n2)
)

The population standard deviations must be known.

The two samples should be independent.
"""


import numpy as np

from scipy.stats import norm


def two_sample_ztest(
    sample1_data,
    sample2_data,
    sd1_sample1_po,
    sd2_Sample2_po,
    sig_level,
    alternative="two-sided"
):

    if len(sample1_data) == 0 or len(sample2_data) == 0:
        raise ValueError("Both samples must contain observations.")

    if not np.all(np.isfinite(sample1_data)):
        raise ValueError("Sample 1 must contain finite values.")

    if not np.all(np.isfinite(sample2_data)):
        raise ValueError("Sample 2 must contain finite values.")

    if (
        not np.isfinite(sd1_sample1_po)
        or not np.isfinite(sd2_Sample2_po)
        or sd1_sample1_po <= 0
        or sd2_Sample2_po <= 0
    ):
        raise ValueError("Population standard deviations must be positive and finite.")

    if not 0 < sig_level < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    if alternative not in ["two-sided", "less", "greater"]:
        raise ValueError("Use two-sided, less, or greater.")


    """Step 1: Calculate Sample Sizes"""

    n1 = len(sample1_data)

    n2 = len(sample2_data)


    """Step 2: Calculate Sample Means"""

    x1_bar = np.mean(sample1_data)

    x2_bar = np.mean(sample2_data)

    print("Sample 1 Mean:", x1_bar)

    print("Sample 2 Mean:", x2_bar)


    """Step 3: Calculate Standard Error"""

    SE = np.sqrt(
        (sd1_sample1_po ** 2 / n1) +
        (sd2_Sample2_po ** 2 / n2)
    )

    print("Standard Error:", SE)


    """Step 4: Calculate Z-statistic"""

    z_stats = (x1_bar - x2_bar) / SE

    print("Z-statistic:", z_stats)


    """Step 5: Calculate Critical Value and P-value"""

    if alternative == "two-sided":

        critical_value = norm.ppf(1 - sig_level / 2)

        p_value = 2 * norm.sf(abs(z_stats))

        reject_h0 = abs(z_stats) > critical_value

    elif alternative == "less":

        critical_value = norm.ppf(sig_level)

        p_value = norm.cdf(z_stats)

        reject_h0 = z_stats < critical_value

    else:

        critical_value = norm.ppf(1 - sig_level)

        p_value = norm.sf(z_stats)

        reject_h0 = z_stats > critical_value

    print("Critical Value:", critical_value)

    print("P-value:", p_value)


    """Step 6: Statistical Decision"""

    if reject_h0:

        print("Reject H0")

        print(
            "There is significant evidence of a difference "
            "between the population means."
        )

    else:

        print("Fail to reject H0")

        print(
            "There is insufficient evidence of a difference "
            "between the population means."
        )

    return z_stats, p_value


"""7. Random Population Example"""

population_sample1 = np.random.randint(
    100,
    1000,
    1000
)

population_sample2 = np.random.randint(
    300,
    1000,
    1000
)


sample1_data = np.random.choice(
    population_sample1,
    size=500,
    replace=True
)

sample2_data = np.random.choice(
    population_sample2,
    size=500,
    replace=True
)


sd1_sample1_po = np.std(population_sample1)

sd2_Sample2_po = np.std(population_sample2)

sig_level = 0.05


result = two_sample_ztest(
    sample1_data,
    sample2_data,
    sd1_sample1_po,
    sd2_Sample2_po,
    sig_level,
    alternative="two-sided"
)


"""8. Two-Sample Z-Test on Iris Dataset

Dataset: iris.csv

We will compare the sepal_length of:

1. Setosa
2. Versicolor

H0:

Both species have the same population mean
sepal length.

H1:

Both species have different population mean
sepal length.
"""


import pandas as pd


df = pd.read_csv("Datasets/iris.csv")

print(df.head())

print(df.columns)

print(df["species"].unique())


"""9. Extract Population Data"""

Group1_population = df[
    df["species"] == "setosa"
]["sepal_length"].dropna().to_numpy()

Group2_population = df[
    df["species"] == "versicolor"
]["sepal_length"].dropna().to_numpy()


"""10. Calculate Population Standard Deviations"""

sd_Group1_population = np.std(Group1_population)

sd_Group2_population = np.std(Group2_population)

print("Group 1 Population SD:", sd_Group1_population)

print("Group 2 Population SD:", sd_Group2_population)


"""11. Create Independent Samples"""

Group1_sample = np.random.choice(
    Group1_population,
    size=30,
    replace=True
)

Group2_sample = np.random.choice(
    Group2_population,
    size=30,
    replace=True
)


"""12. Perform Two-Sample Z-Test"""

sig_level = 0.05

result = two_sample_ztest(
    Group1_sample,
    Group2_sample,
    sd_Group1_population,
    sd_Group2_population,
    sig_level,
    alternative="two-sided"
)


"""13. Important Points

1. Two-Sample Z-Test compares two independent
   population means.

2. Population standard deviations must be known.

3. Standard Error depends on both population
   standard deviations and sample sizes.

4. The two samples must be independent.

5. Two-tailed tests check differences in both
   directions.

6. P-value <= significance level:
   Reject H0.

7. P-value > significance level:
   Fail to reject H0.

8. A significant result indicates evidence of
   a difference in population means.

9. Z-Test and T-Test have different assumptions.
   When population standard deviations are unknown,
   a two-sample T-Test is generally more appropriate.
"""
