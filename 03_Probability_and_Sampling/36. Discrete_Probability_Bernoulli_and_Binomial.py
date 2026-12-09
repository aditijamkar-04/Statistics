
"""
Statistics Practice
Source notebook: 12. Pareto Distribution, discrete probability distribution.ipynb

Topic: Discrete Probability, Bernoulli and Binomial Distribution
Date: 13th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


"""1. Discrete Probability Distribution

A discrete random variable takes countable outcomes.

Its probability distribution is represented using PMF.

PMF = Probability Mass Function

Examples:
1. Discrete Uniform Distribution
2. Bernoulli Distribution
3. Binomial Distribution
"""


"""2. Bernoulli Distribution

Bernoulli distribution is a discrete probability distribution
with only two possible outcomes:

1. Success
2. Failure

Let:

p = Probability of success
1-p = Probability of failure

Example: Tossing a coin.

X = 1 represents getting Head (Success).
X = 0 represents getting Tail (Failure).

P(X = 1) = p
P(X = 0) = 1-p

X ~ Bernoulli(p)
"""


"""3. Bernoulli Distribution - Probability Table

X       P(X)
1       p
0       1-p

Mean:

E(X) = 1*p + 0*(1-p)
     = p

Variance:

Var(X) = E(X^2) - (E(X))^2
       = p(1-p)

Standard Deviation:

SD(X) = sqrt(p(1-p))
"""


"""4. Bernoulli Distribution - Example

Consider a dataset with a binary target:

Diabetic = 1
Non-diabetic = 0

Each observation can be represented as a Bernoulli event.

X = 1 represents Diabetic.
X = 0 represents Non-diabetic.

Similarly, in the Iris dataset:

X = 1 represents Setosa.
X = 0 represents Not Setosa.

This is an example of binary classification.
"""


"""5. Bernoulli Distribution - Python Example"""

p = 0.5

bernoulli_data = stats.bernoulli.rvs(p, size=1000)

print("First 20 observations:")
print(bernoulli_data[:20])

print("Theoretical Mean:", stats.bernoulli.mean(p))
print("Theoretical Variance:", stats.bernoulli.var(p))
print("Theoretical Standard Deviation:", stats.bernoulli.std(p))


"""6. Visualize Bernoulli Distribution"""

values = [0, 1]

probabilities = [1-p, p]

plt.bar(values, probabilities)
plt.xlabel("Outcome")
plt.ylabel("Probability")
plt.title("Bernoulli Distribution")
plt.xticks([0, 1])
plt.show()


"""7. Binomial Distribution

A collection of independent Bernoulli trials forms
a Binomial Distribution.

Example:
Tossing a coin four times and getting exactly three heads.

Each toss is a Bernoulli trial.

Let:

n = Number of trials
r = Number of favourable outcomes
p = Probability of success
1-p = Probability of failure

Binomial Probability Formula:

P(X = r) = nCr * p^r * (1-p)^(n-r)

Where nCr represents the number of ways
to select r successes from n trials.
"""


"""8. Binomial Distribution - Example

Tossing a coin four times.

T1 -> Head or Tail
T2 -> Head or Tail
T3 -> Head or Tail
T4 -> Head or Tail

Each toss is a Bernoulli event.

Probability of success = p
Probability of failure = 1-p

We want exactly 3 heads.

n = 4
r = 3
p = 0.5
"""


"""9. Calculate Binomial Probability"""

n = 4
r = 3
p = 0.5

probability = stats.binom.pmf(r, n, p)

print("Probability of getting exactly 3 heads:", probability)


"""10. Binomial Distribution - Classification Example

Consider a dataset containing 100 observations.

Target:
Diabetic = 1
Non-diabetic = 0

Let:

n = 100
r = 50
p = 0.5

The probability of exactly 50 successes is:

P(X = 50) = 100C50 * (0.5)^50 * (0.5)^50

This calculation assumes independent observations
with the same probability of success.
"""


"""11. Calculate Binomial Probability for n=100"""

n = 100
r = 50
p = 0.5

probability = stats.binom.pmf(r, n, p)

print("Probability of exactly 50 successes:", probability)


"""12. Visualize Binomial Distribution"""

n = 10
p = 0.5

x = np.arange(0, n + 1)

probabilities = stats.binom.pmf(x, n, p)

plt.bar(x, probabilities)
plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.title("Binomial Distribution")
plt.show()
