"""17th OCT 2026

Random variable:
A random variable is a function or mapping.

Example: Tossing a coin twice and getting x heads.
Sample space: SS = {HH, HT, TH, TT}
X = number of heads
X = 0 means 0 heads
X = 1 means 1 head
X = 2 means 2 heads

Based on the values a random variable takes, it is classified into two types:
1. Discrete random variable: x = 2, 3, 4, 5, ...
2. Continuous random variable: x = 2.3, 5.6, ...

Distribution function:
Sample space -> real value -> probability

Discrete RV -> Probability Mass Function (PMF)
Continuous RV -> Probability Density Function (PDF)

Gaussian distribution:
Every distribution has distribution parameters.
Let X be any continuous random variable.
X ~ GD(mean, sd)

It is a continuous probability distribution with parameters mean and standard deviation. Its PDF is symmetric about the mean (bell-shaped).

If a distribution is Gaussian, its PDF is definitely bell-shaped. Every bell-shaped distribution is not Gaussian.

Observations:
1. As the standard deviation increases, the PDF of a Gaussian becomes wider.
2. PDF:
   f(x) = (1 / (sqrt(2*pi) * sigma)) * e^(-((mu-x)**2) / (2*sigma**2))

sigma -> standard deviation
mu -> mean
e -> Euler's number
x -> data point

Assume mu = 0 and sd = 1:
x = 0 -> y = 1 (peak of the distribution is 1/sqrt(2*pi))
x = 1 -> y = 0.36787944117
x = 2 -> y = 0.13533528323
x = 3 -> y = 0.04978706836

As x increases, y decreases exponentially with a quadratic exponent.

X ~ GD(mean, sd) also follows the empirical properties of the Gaussian distribution:
(mu - sigma) to (mu + sigma) -> 1st standard deviation range -> 68.2%
(mu - 2*sigma) to (mu + 2*sigma) -> 2nd standard deviation range -> 95.4%
(mu - 3*sigma) to (mu + 3*sigma) -> 3rd standard deviation range -> 99.7%

Example:
X = salary of people in a city
X ~ GD(mean, sd)
mean = 50000, sd = 10000

(mu - 2*sigma) to (mu + 2*sigma)
(50000 - 2*10000) to (50000 + 2*10000)
[30000, 70000] -> 95.4%

If the distribution is Gaussian, the CDF will give the best result.
erf(0) = 0
erf(-infinity) = -1
erf(+infinity) = +1

Price -> ascending order -> sort
"""

import pandas as pd
import seaborn as sns

df = pd.read_csv("Datasets/laptop_data.csv")

sns.distplot(df["Price"])

import numpy as np
import math

def Gaussian_CDF(data):
    result = []
    meu = np.mean(data)
    sd = np.std(data)

    for i in data:
        a1 = (i - meu) / (np.sqrt(2) * sd)
        ans = 1/2 * (1 + math.erf(a1))
        result.append(ans)

    return np.array(result)

data = np.sort(df["Price"])
cdf_values = Gaussian_CDF(data)

cdf_values

import matplotlib.pyplot as plt

plt.xlabel("x_values")
plt.ylabel("CDF values")
plt.title("CDF")
plt.plot(data, cdf_values)
plt.show()
