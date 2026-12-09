
"""
Statistics Practice
Source notebook: 3. Chebysheves, Gaussian distribution.ipynb

Topics:
1. Sampling Distribution of Sample Mean
2. Central Limit Theorem
3. Gaussian CDF
4. Iris Dataset - Setosa Petal Length

23rd OCT 2026

Sampling Distribution of Sample Mean:

Let X be any continuous random variable.

Randomly select multiple samples from the population.

Sample 1 -> 30 observations -> x1_bar
Sample 2 -> 30 observations -> x2_bar
Sample 3 -> 30 observations -> x3_bar

Similarly, select m samples.

The distribution of all sample means is called
the Sampling Distribution of Sample Mean.

Central Limit Theorem (CLT):

Let X follow any distribution with:

Population Mean = mu
Population Standard Deviation = sigma

Conditions:
1. Population mean must be finite.
2. Population variance must be finite.
3. Samples should be randomly selected and independent.

As sample size increases, the sampling distribution
of sample mean approaches a Gaussian distribution.

Sample size >= 30 is a commonly used rule of thumb,
not a strict guarantee.

Properties:

Mean of Sampling Distribution = Population Mean

Standard Error = Population SD / sqrt(sample_size)

Gaussian CDF:

CDF gives the probability that a random variable
is less than or equal to a particular value.

CDF(x) = 0.5 * (1 + erf((x - mean) / (sqrt(2) * sd)))

Iris Dataset:

Estimate the average Petal Length of Setosa species
using repeated random sampling.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import math


def central_limit_theorem(data, no_of_samples, sample_size):

    result = []

    for i in range(no_of_samples):

        sample = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        result.append(np.mean(sample))

    return np.array(result)


data = np.random.randint(1, 1000, 1000)

no_of_samples = 1000
sample_size = 30

data = central_limit_theorem(
    data,
    no_of_samples,
    sample_size
)


print(data)

sns.histplot(data, kde=True)
plt.title("Sampling Distribution of Sample Mean")
plt.show()


df = pd.read_csv("Datasets/laptop_data.csv")

data1 = df["Price"]

no_of_samples = 1000
sample_size = 30

data2 = central_limit_theorem(
    data1,
    no_of_samples,
    sample_size
)


sns.histplot(data2, kde=True)
plt.title("Sampling Distribution of Laptop Prices")
plt.show()


def Gaussian_CDF(data):

    result = []

    mean = np.mean(data)
    sd = np.std(data)

    if sd == 0:
        raise ValueError("Standard deviation must be greater than zero")

    for i in data:

        ans = (i - mean) / (np.sqrt(2) * sd)

        res = 0.5 * (1 + math.erf(ans))

        result.append(res)

    return np.array(result)


data3 = np.sort(data2)

cdf_values = Gaussian_CDF(data3)


plt.xlabel("price_values")
plt.ylabel("cdf_values")
plt.title("CDF for GD")

plt.plot(data3, cdf_values)

plt.show()


# Estimate the average Petal Length of Setosa

df1 = pd.read_csv("Datasets/iris.csv")

df1.columns


setosa = df1[df1["species"] == "setosa"]


print(df1.columns.tolist())


data4 = setosa["petal_length"]


no_of_samples = 1000
sample_size = 30

setosa_pl = central_limit_theorem(
    data4,
    no_of_samples,
    sample_size
)


print("Estimated Average Petal Length of Setosa:")
print(np.mean(setosa_pl))
