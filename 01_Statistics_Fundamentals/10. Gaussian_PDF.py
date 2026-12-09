
"""
Statistics Practice

Topic: Gaussian Distribution PDF

Gaussian Distribution:

A Gaussian distribution is also called a Normal Distribution.

It is a continuous probability distribution with
a bell-shaped curve.

Parameters:

1. Mean (mu)
2. Standard Deviation (sigma)

Gaussian PDF Formula:

f(x) = (1 / (sigma * sqrt(2*pi))) *
       exp(-0.5 * ((x - mu) / sigma)**2)

Properties of Gaussian Distribution:

1. It is symmetric around the mean.
2. Mean = Median = Mode.
3. Skewness = 0.
4. Excess Kurtosis = 0.
5. Total Area Under the Curve = 1.
6. Increasing standard deviation makes the curve wider.
7. Mean determines the centre of the distribution.

Empirical Rule:

Mean ± 1 SD = 68.2%
Mean ± 2 SD = 95.4%
Mean ± 3 SD = 99.7%
"""

import numpy as np
import matplotlib.pyplot as plt


def Gaussian_PDF(data, mean, sd):

    pdf = (1 / (sd * np.sqrt(2 * np.pi))) * np.exp(
        -0.5 * ((data - mean) / sd) ** 2
    )

    return pdf


data = np.linspace(-10, 10, 1000)

mean = 0
sd = 1

pdf_values = Gaussian_PDF(data, mean, sd)

plt.plot(data, pdf_values)

plt.xlabel("X")
plt.ylabel("PDF")
plt.title("Gaussian Distribution PDF")

plt.show()
