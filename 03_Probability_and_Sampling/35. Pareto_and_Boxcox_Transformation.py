
"""
Statistics Practice
Source notebook: 12. Pareto Distribution, discrete probability distribution.ipynb

Topic: Pareto Distribution and Box-Cox Transformation
Date: 12th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


"""1. Non-Gaussian Distributions

Examples:
1. Pareto Distribution
2. Exponential Distribution
3. Logistic Distribution
4. Weibull Distribution
5. Gamma Distribution

These are examples of non-Gaussian distributions.

Power transformations can sometimes make non-Gaussian
data more closely resemble a Gaussian distribution.
"""


"""2. Log-Normal Distribution

Let X be a continuous random variable.

If X follows a log-normal distribution,
then log(X) follows a normal distribution.

X ~ Lognormal(mean, standard deviation)

log(X) ~ Gaussian Distribution
"""


"""3. Box-Cox Transformation

Box-Cox transformation is used to transform positive,
non-Gaussian data into data that may be closer to
a Gaussian distribution.

Let:

X = [x1, x2, x3, ..., xn]

After transformation:

Y = [y1, y2, y3, ..., yn]

Formula:

y = (x^lambda - 1) / lambda       when lambda != 0

y = log(x)                        when lambda = 0

stats.boxcox() returns two values:

1. Transformed data
2. Estimated lambda value

Important:
Box-Cox transformation requires strictly positive values.
It does not guarantee a Gaussian distribution.
"""


"""4. Applications of Non-Gaussian Distributions

1. Uniform Distribution
2. Pareto Distribution
3. Log-Normal Distribution
4. Gamma Distribution

Distributions are theoretical models that describe
how a random variable behaves.
"""


"""5. Real-World Example: Maximum Rainfall

Consider a civil engineer planning the construction of a dam.

The engineer needs to estimate:
1. Required dam height.
2. Required dam depth.
3. Maximum rainfall in a single day.

Suppose rainfall data is collected over 50 years.

Assume there are 200 observations of maximum daily rainfall.

Example observations:
5 cm
8 cm
15 cm
20 cm

The observed maximum rainfall is 20 cm.

Let X represent maximum daily rainfall.

P(X >= 20) = 1 / 200 = 0.005

However, this estimate is based on limited observations.

We can fit suitable probability distributions
to understand extreme rainfall behaviour.

Possible distributions include:
1. Gaussian
2. Log-Normal
3. Pareto
4. Uniform
5. Weibull

The Weibull distribution may be a suitable candidate
for this example, depending on the data.

After fitting a suitable distribution,
we can construct its CDF.

P(X >= 20) = 1 - P(X < 20)

For a continuous random variable:

P(X >= 20) = 1 - F(20)

This probability can help in risk analysis
and engineering decisions.
"""


"""6. Load Datasets"""

df1 = pd.read_csv("Datasets/iris.csv")

df2 = pd.read_csv("Datasets/laptop_data.csv")

df1.columns


"""7. Visualize Iris Sepal Length"""

sns.histplot(df1["sepal_length"], kde=True)
plt.show()


"""8. Generate Pareto Distributed Random Values

b = Shape parameter (alpha)
size = Number of random observations
"""

from scipy.stats import pareto

b = 2.62

r = pareto.rvs(b, size=1000)


"""9. Visualize Pareto Distribution"""

sns.histplot(r, kde=True)
plt.title("Pareto Distribution")
plt.show()


"""10. Apply Box-Cox Transformation"""

transformed_data, lambda_value = stats.boxcox(r)


"""11. Display Transformed Data"""

transformed_data


"""12. Display Lambda Value"""

lambda_value


"""13. Visualize Transformed Data"""

sns.histplot(transformed_data, kde=True)
plt.title("Box-Cox Transformed Data")
plt.show()


"""14. Display Original Pareto Data"""
