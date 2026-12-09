
"""
Statistics Practice
Source notebook: 11. Relationship between the Random variables.ipynb
Date: 5th November 2026

Topic: Uniform Distribution
"""

import scipy.stats as stats
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


"""1. Uniform Distribution

Uniform distribution is a probability distribution in which
all possible outcomes have equal probability.

Examples:

np.random.rand()  -> Uniform random numbers between 0 and 1.
np.random.randn() -> Standard normal random numbers with
                     mean = 0 and standard deviation = 1.

Applications:

Randomly splitting a dataset into training and testing sets.

Example:

Total dataset = 1000 observations

Training dataset = 70%
Testing dataset = 30%

Each observation has an equal chance of being selected
during random sampling.

Example:

Iris dataset = 150 observations
Sample size = 30

Probability of selecting an observation:

30 / 150 = 0.2 = 20%

Types of Uniform Distribution:

1. Discrete Uniform Distribution
2. Continuous Uniform Distribution
"""


"""2. Discrete Uniform Distribution

Discrete uniform distribution is a probability distribution
where a finite number of outcomes have equal probability.

Example: Rolling a fair dice.

Sample space:

S = {1, 2, 3, 4, 5, 6}

Probability of each outcome:

P(X = 1) = 1/6
P(X = 2) = 1/6
P(X = 3) = 1/6
P(X = 4) = 1/6
P(X = 5) = 1/6
P(X = 6) = 1/6

If X follows a discrete uniform distribution:

X ~ Uniform(a, b)

Where:

a = Lower limit
b = Upper limit

Number of possible outcomes:

n = b - a + 1

Probability Mass Function (PMF):

P(X = x) = 1/n

Mean:

E(X) = (a + b) / 2
"""


"""Dice Example"""

a = 1
b = 6

n = b - a + 1

probability = 1 / n

mean = (a + b) / 2

print("Number of outcomes:", n)
print("Probability of each outcome:", probability)
print("Mean:", mean)


"""Dice Rolling Simulation"""

dice_results = np.random.randint(
    low=1,
    high=7,
    size=1000
)

print(dice_results)

pd.Series(dice_results).value_counts().sort_index().plot(
    kind="bar"
)

plt.xlabel("Dice Outcome")
plt.ylabel("Frequency")
plt.title("Discrete Uniform Distribution")
plt.show()


"""3. Continuous Uniform Distribution

Continuous uniform distribution is a probability distribution
where every value within a given interval has the same
probability density.

X ~ Uniform(a, b)

Where:

a = Lower limit
b = Upper limit

Probability Density Function (PDF):

f(x) = 1 / (b - a), for a <= x <= b

f(x) = 0, otherwise

Mean:

E(X) = (a + b) / 2

In a continuous distribution, the probability of obtaining
one exact value is zero. Probability is calculated over
an interval.
"""


"""Continuous Uniform Distribution Example"""

a = 0
b = 1

data = np.random.uniform(
    low=a,
    high=b,
    size=1000
)

print(data)


"""Uniform Distribution Visualization"""

plt.hist(data, bins=30, density=True)

plt.xlabel("Values")
plt.ylabel("Density")
plt.title("Continuous Uniform Distribution")
plt.show()


"""4. Checking Uniform Distribution using QQ Plot

A QQ plot compares the quantiles of sample data with
the quantiles of a theoretical distribution.

If the points approximately follow a straight line,
the sample may be consistent with the selected distribution.

The original notebook uses scipy.stats.probplot()
with stats.uniform.
"""


"""Sample Size = 1000"""

data = np.random.uniform(
    low=0.0,
    high=1.0,
    size=1000
)

stats.probplot(
    data,
    dist=stats.uniform,
    plot=plt
)

plt.title("Uniform Distribution QQ Plot - 1000 Samples")
plt.show()


"""Sample Size = 100"""

data1 = np.random.uniform(
    low=0.0,
    high=1.0,
    size=100
)


"""Sample Size = 50"""

data2 = np.random.uniform(
    low=0.0,
    high=1.0,
    size=50
)


"""QQ Plot for 100 Samples"""

stats.probplot(
    data1,
    dist=stats.uniform,
    plot=plt
)

plt.title("Uniform Distribution QQ Plot - 100 Samples")
plt.show()


"""QQ Plot for 50 Samples"""

stats.probplot(
    data2,
    dist=stats.uniform,
    plot=plt
)

plt.title("Uniform Distribution QQ Plot - 50 Samples")
plt.show()
