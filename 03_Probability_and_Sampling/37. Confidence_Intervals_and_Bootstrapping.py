
"""
Statistics Practice
Source notebook: 12. Pareto Distribution, discrete probability distribution.ipynb

Topic: Confidence Intervals and Bootstrapping
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


"""1. Point Estimation

Let X represent a continuous random variable.

Example:
X represents the heights of students in a class.

Suppose we have the following sample:

180, 182, 168, 169, 189, 190,
192, 194, 184, 188, 174, 176

Sample mean:

X_bar = (Sum of observations) / n

The sample mean is used as a point estimate
of the population mean.

Point estimation provides a single estimated value
for an unknown population parameter.
"""


"""2. Calculate Sample Mean"""

heights = np.array([
    180, 182, 168, 169, 189, 190,
    192, 194, 184, 188, 174, 176
])

sample_mean = np.mean(heights)

print("Sample Mean:", sample_mean)


"""3. Confidence Interval

A confidence interval provides a range of plausible values
for an unknown population parameter.

For example:

We estimate the population mean using a 95% confidence interval.

A 95% confidence level means that if we repeatedly
take samples and construct intervals using the same method,
approximately 95% of those intervals will contain
the true population mean.

It does not mean that the fixed population mean has
a 95% probability of being inside one already-calculated interval.
"""


"""4. Empirical Properties of Gaussian Distribution

For a Gaussian distribution:

Approximately 68% of observations lie within:

[mean - 1*SD, mean + 1*SD]

Approximately 95% of observations lie within:

[mean - 2*SD, mean + 2*SD]

Approximately 99.7% of observations lie within:

[mean - 3*SD, mean + 3*SD]

These are properties of the distribution of observations.

They are not directly the confidence intervals
for a population mean.
"""


"""5. Visualize Sample Distribution"""

sns.histplot(heights, kde=True)
plt.axvline(sample_mean, linestyle="--")
plt.title("Distribution of Student Heights")
plt.xlabel("Height")
plt.show()


"""6. Confidence Interval for Population Mean

Case 1: Population standard deviation is known.

When the population standard deviation is known,
we can use the Z-based confidence interval.

Formula:

Sample Mean +/- Z * (Population SD / sqrt(n))

For a 95% confidence interval:

Z = 1.96

The Central Limit Theorem helps justify the
normal approximation for sufficiently large samples,
under suitable conditions.
"""


"""7. Calculate Confidence Interval When Population SD Is Known"""

population_sd = 5
confidence_level = 0.95

n = len(heights)

standard_error = population_sd / np.sqrt(n)

z_value = stats.norm.ppf(1 - (1 - confidence_level) / 2)

margin_of_error = z_value * standard_error

lower_limit = sample_mean - margin_of_error
upper_limit = sample_mean + margin_of_error

print("95% Confidence Interval (Known SD):")
print(lower_limit, upper_limit)


"""8. Confidence Interval When Population SD Is Unknown

Case 2: Population standard deviation is unknown.

We estimate the population standard deviation
using the sample standard deviation.

In this situation, we use Student's t-distribution.

Formula:

Sample Mean +/- t * (Sample SD / sqrt(n))

Degrees of freedom:

df = n - 1

The t-distribution is especially useful for
small samples when the population is approximately normal.
"""


"""9. Calculate Confidence Interval Using Student's t-Distribution"""

sample_sd = np.std(heights, ddof=1)

degrees_of_freedom = n - 1

t_value = stats.t.ppf(
    1 - (1 - confidence_level) / 2,
    degrees_of_freedom
)

standard_error = sample_sd / np.sqrt(n)

margin_of_error = t_value * standard_error

lower_limit = sample_mean - margin_of_error
upper_limit = sample_mean + margin_of_error

print("95% Confidence Interval (Unknown SD):")
print(lower_limit, upper_limit)


"""10. Different Confidence Levels

We can calculate confidence intervals at different levels:

90% Confidence Interval
95% Confidence Interval
99% Confidence Interval

Higher confidence levels generally produce wider intervals.
"""


"""11. Calculate Confidence Intervals at Different Levels"""

for confidence_level in [0.90, 0.95, 0.99]:

    t_value = stats.t.ppf(
        1 - (1 - confidence_level) / 2,
        degrees_of_freedom
    )

    margin_of_error = t_value * standard_error

    lower_limit = sample_mean - margin_of_error
    upper_limit = sample_mean + margin_of_error

    print(
        f"{confidence_level * 100}% Confidence Interval:",
        (lower_limit, upper_limit)
    )


"""12. Empirical Bootstrapping

Bootstrapping is a resampling technique.

It repeatedly draws samples from the original dataset
with replacement.

Each bootstrap sample is used to calculate
a statistic such as the mean or median.

The collection of bootstrap statistics helps us
understand the sampling distribution and estimate
confidence intervals.

Bootstrapping is a computer-based statistical method.
"""


"""13. Bootstrap Sampling - Mean"""

np.random.seed(42)

bootstrap_means = []

number_of_bootstrap_samples = 1000

for i in range(number_of_bootstrap_samples):

    bootstrap_sample = np.random.choice(
        heights,
        size=len(heights),
        replace=True
    )

    bootstrap_means.append(np.mean(bootstrap_sample))

bootstrap_means = np.array(bootstrap_means)

print("Original Sample Mean:", sample_mean)

print("Bootstrap Mean:", np.mean(bootstrap_means))


"""14. Visualize Bootstrap Sampling Distribution"""

sns.histplot(bootstrap_means, kde=True)

plt.axvline(
    sample_mean,
    linestyle="--",
    label="Original Sample Mean"
)

plt.title("Bootstrap Sampling Distribution of Mean")
plt.xlabel("Bootstrap Mean")
plt.legend()
plt.show()


"""15. Bootstrap Confidence Interval

A percentile-based bootstrap confidence interval
can be estimated using the bootstrap distribution.

For a 95% confidence interval:

Lower limit = 2.5th percentile
Upper limit = 97.5th percentile
"""

lower_limit = np.percentile(bootstrap_means, 2.5)

upper_limit = np.percentile(bootstrap_means, 97.5)

print("95% Bootstrap Confidence Interval:")
print(lower_limit, upper_limit)
