
"""
Statistics Practice
Source notebook: 3. Chebysheves, Gaussian distribution.ipynb

Topics:
1. Gaussian Distribution Properties
2. Empirical Rule
3. Chebyshev's Inequality

23rd OCT 2026

Gaussian Distribution Properties:

1. Skewness = 0
2. Excess Kurtosis = 0
3. As standard deviation increases, PDF becomes wider.
4. Empirical properties of Gaussian Distribution:

   1st range (Mean ± 1 SD) = 68.2%
   2nd range (Mean ± 2 SD) = 95.4%
   3rd range (Mean ± 3 SD) = 99.7%

5. AUC = 1

Let X be a continuous random variable.

X ~ GD(mean, sd)

The empirical rule applies to Gaussian distributions.

Chebyshev's Inequality:

Let X follow any distribution (Gaussian or Non-Gaussian)
with finite mean and finite standard deviation.

P(mean - k*sd <= X <= mean + k*sd) >= 1 - 1/k**2

Salary Example:

Mean = 60000
SD = 10000

For k = 2:

Lower Limit = 60000 - (2 * 10000) = 40000
Upper Limit = 60000 + (2 * 10000) = 80000

Minimum proportion = 1 - 1/(2**2)
                   = 0.75
                   = 75%

Therefore, at least 75% of people have salaries
between 40000 and 80000.

For k = 1.5:

Minimum proportion = 1 - 1/(1.5**2)
                   = 0.5556
                   = 55.56%

Note:
Chebyshev's inequality requires k > 1.
"""

import numpy as np


def chebysheves_inequality(data, k):

    if k <= 1:
        raise ValueError("k must be greater than 1")

    mean = np.mean(data)
    sd = np.std(data)

    LL = mean - k * sd
    UL = mean + k * sd

    per = (1 - (1 / k**2)) * 100

    return (LL, UL), per


data = np.random.uniform(0, 1, 100)

k = 2

print(chebysheves_inequality(data, k))
