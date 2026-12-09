
"""
Statistics Practice
Source notebook: 13. Emperical Bootstrapinng,Hypothesis.ipynb

Topic: Empirical Bootstrapping and Confidence Intervals
Date: 14th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


"""1. Confidence Interval Estimation

Let X be a continuous random variable.

X can follow any distribution.

We want to estimate the population mean with a 95% CI.

Case 1: Population SD is known.
1. Central Limit Theorem
2. Empirical properties of Gaussian Distribution

Case 2: Population SD is unknown.
1. Student's t-distribution
"""


"""2. Empirical Bootstrapping

Empirical Bootstrapping is a non-parametric resampling technique
used to estimate confidence intervals.

It does not require us to assume a particular
probability distribution for the population.

Let:

X = [x1, x2, x3, ..., x10]

n = 10 observations

We randomly select data points from the original dataset
with replacement.

Each bootstrap sample is used to calculate a statistic,
such as mean or median.

We repeat this process many times.

The resulting statistics form a bootstrap distribution.
"""


"""3. Bootstrap Confidence Interval for Median

Suppose:

k = 1000 bootstrap samples

For each sample, calculate its median.

m1, m2, m3, ..., m1000

Sort all the median values in ascending order.

For a 95% confidence interval:

Lower Limit = 2.5th percentile
Upper Limit = 97.5th percentile

The percentile interval is:

[Lower Limit, Upper Limit]

Sampling is performed with replacement.
"""


"""4. Function to Estimate Median Confidence Interval"""

def Empirical_Boostrapping_to_estimate_median(
    data,
    no_of_samples,
    sample_size
):

    median_lst = []

    for i in range(no_of_samples):

        samples = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        median_lst.append(np.median(samples))

    arr = np.array(median_lst)

    sorted_arr = np.sort(arr)

    LL = np.percentile(sorted_arr, 2.5)

    UL = np.percentile(sorted_arr, 97.5)

    return [LL, UL]


"""5. Estimate Median Range for 95% CI"""

data = np.random.randint(150, 200, 1000)

no_of_samples = 1000

sample_size = 30

result = Empirical_Boostrapping_to_estimate_median(
    data,
    no_of_samples,
    sample_size
)

print("95% Median Confidence Interval:", result)


"""6. Generalized Empirical Bootstrapping

This function estimates a confidence interval
for a given confidence level.

Let:

ci = Confidence level

c = 1 - ci

Lower percentile = 100 * (c / 2)

Upper percentile = 100 * (1 - c / 2)
"""


"""7. Generalized Bootstrapping Function"""

def generalized_empirical_boostrapping(
    data,
    no_of_samples,
    sample_size,
    ci
):

    median_lst = []

    for i in range(no_of_samples):

        samples = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        median_lst.append(np.median(samples))

    arr = np.array(median_lst)

    sorted_arr = np.sort(arr)

    c = 1 - ci

    LL_per = 100 * (c / 2)

    UL_per = 100 * (1 - (c / 2))

    LL = np.percentile(sorted_arr, LL_per)

    UL = np.percentile(sorted_arr, UL_per)

    return [LL, UL]


"""8. Estimate Median Range for 90% CI"""

data = np.random.randint(150, 200, 1000)

no_of_samples = 1000

sample_size = 30

ci = 0.90

result = generalized_empirical_boostrapping(
    data,
    no_of_samples,
    sample_size,
    ci
)

print("90% Median Confidence Interval:", result)


"""9. Calculate Confidence Interval Percentiles"""

ci = 0.95

c = 1 - ci

c


"""10. Lower Limit Percentile"""

LL = 100 * (c / 2)

LL


"""11. Upper Limit Percentile"""

UL = (1 - (c / 2)) * 100

UL


"""12. Load Iris Dataset"""

df = pd.read_csv("Datasets/iris.csv")

df


"""13. Select Petal Length"""

data1 = df["petal_length"]


"""14. Estimate Petal Length Median Range for 90% CI"""

data1 = df["petal_length"]

no_of_samples = 1000

sample_size = 30

ci = 0.90

generalized_empirical_boostrapping(
    data1,
    no_of_samples,
    sample_size,
    ci
)


"""15. Estimate Standard Deviation Range of Petal Length

We can also use bootstrapping to estimate
the confidence interval of standard deviation.

For every bootstrap sample, calculate its standard deviation.

Then calculate the lower and upper percentiles
of the bootstrap distribution.
"""


"""16. Function to Estimate Standard Deviation Confidence Interval"""

def estimate_sd_range_PL_CI(
    data,
    no_of_samples,
    sample_size,
    ci
):

    sd_lst = []

    for i in range(no_of_samples):

        samples = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        sd_lst.append(np.std(samples))

    arr = np.array(sd_lst)

    sorted_arr = np.sort(arr)

    c = 1 - ci

    LL_per = 100 * (c / 2)

    UL_per = 100 * (1 - (c / 2))

    LL = np.percentile(sorted_arr, LL_per)

    UL = np.percentile(sorted_arr, UL_per)

    return [LL, UL]


"""17. Estimate Petal Length SD Range for 95% CI"""

data1 = df["petal_length"]

no_of_samples = 1000

sample_size = 30

ci = 0.95

result = estimate_sd_range_PL_CI(
    data1,
    no_of_samples,
    sample_size,
    ci
)

print("95% SD Confidence Interval:", result)


"""18. Estimate 90th Percentile Range of Sepal Length

Original notebook task:

Estimate a 90th percentile range of Sepal Length
for a 90% confidence interval.

This task was given as a heading only.
No implementation was provided in the original notebook.
"""
