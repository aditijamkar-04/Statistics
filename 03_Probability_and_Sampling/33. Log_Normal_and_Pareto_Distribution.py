
"""
Statistics Practice
Source notebook: 11. Relationship between the Random variables.ipynb
Date: 6th November 2026

Topic: Log-Normal and Pareto Distribution
"""


"""1. Log-Normal Distribution

Log-normal distribution is a continuous probability distribution
with a right-skewed shape and a heavy right tail.

A random variable X follows a log-normal distribution if:

log(X) follows a normal distribution.

If:

X ~ Log-Normal

Then:

log(X) ~ Normal Distribution

Distribution parameters:

Mean and standard deviation of the underlying normal distribution.

Observations:

1. As standard deviation varies, the PDF changes.
2. As standard deviation increases, the distribution
   becomes more spread out.

Applications:

1. Length of comments posted on internet forums.
2. Dwell time on specific articles.

Dwell time means the time spent on a particular article.

How to check whether data follows a log-normal distribution:

1. Take the logarithm of the original data.
2. Generate a QQ plot of the transformed data.
3. Compare it with a normal distribution.

If the log-transformed data approximately follows
a normal distribution, the original data may follow
a log-normal distribution.
"""


"""2. Pareto Distribution

Pareto distribution is a continuous probability distribution
that follows a power-law pattern.

It is commonly associated with the Pareto Principle,
also known as the 80:20 rule.

The 80:20 rule suggests that approximately 80% of outcomes
may come from 20% of causes in certain situations.

Distribution parameters:

xm    -> Scale parameter
alpha -> Shape parameter

Observations:

1. The PDF changes based on the alpha value.
2. As alpha increases, the tail becomes thinner.
3. Pareto distributions can have heavy tails.

Important:

The Central Limit Theorem has conditions.
For some Pareto distributions, the population mean or
variance may not be finite. Therefore, the usual CLT
cannot be applied without checking its assumptions.

For a Pareto distribution:

Mean exists when alpha > 1.
Variance exists when alpha > 2.
"""


"""3. Power Transformation

Power transformations are used to reduce skewness
and make data more suitable for statistical analysis.

Box-Cox transformation:

y = (x^lambda - 1) / lambda, when lambda != 0

y = log(x), when lambda = 0

The Box-Cox transformation requires strictly positive
input values.

The lambda parameter controls the transformation.

A suitable lambda can be estimated from the data.
"""


"""4. Box-Cox Transformation Example"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


data = np.random.pareto(
    a=3,
    size=1000
) + 1


"""Original Data Distribution"""

sns.histplot(data, kde=True)
plt.title("Original Pareto Data")
plt.show()


"""Box-Cox Transformation"""

transform_data, lambda_value = stats.boxcox(data)

print("Lambda Value:", lambda_value)


"""Transformed Data Distribution"""

sns.histplot(transform_data, kde=True)
plt.title("Box-Cox Transformed Data")
plt.show()


"""QQ Plot of Transformed Data"""

stats.probplot(
    transform_data,
    dist="norm",
    plot=plt
)

plt.title("QQ Plot of Box-Cox Transformed Data")
plt.show()
