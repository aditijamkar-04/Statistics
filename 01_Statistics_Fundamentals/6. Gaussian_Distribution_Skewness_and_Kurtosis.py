"""22nd OCT 2026

Gaussian distribution:
If the distribution is Gaussian, then CDF is very important.

Properties:
1. As standard deviation increases, PDF becomes wider.
2. x = 0 -> peak of distribution = 1/sqrt(2*pi) for the standard Gaussian.
3. As x increases, y decreases exponentially with a quadratic exponent.
4. AUC = 0 (as written in the original notes).
5. Empirical properties of the Gaussian distribution.

First moment:
Mean, median, mode

Second moment:
Variance, standard deviation, range

How to check whether a distribution is Gaussian?
There is no exact way to check it. The notes list:
1. Distribution plot
2. Skewness
3. Kurtosis
4. Q-Q plot
5. Boxplot
6. Anderson-Darling (AD) test
7. KS test

Skewness:
Skewness is the third moment in statistics. It tells how far a distribution is from being symmetric.

1. Symmetric distribution: deviation is the same on both sides (50%-50%).
2. Left-skewed distribution: deviation is greater on the left side.
3. Right-skewed distribution: deviation is greater on the right side.

Skewness = (1/n) * sum((x_bar - xi)**3) / sd**3

sd -> standard deviation
x_bar -> mean
xi -> data point
x_bar - xi -> deviation

Skewness = 0 -> Gaussian distribution / bell-shaped (as stated in the notes)
Skewness > 0 -> right-skewed distribution
Skewness < 0 -> left-skewed distribution

Example 1:
data = [1, 2, 3, 4, 5]
The mean is 3. The sum of cubed deviations is 0, so skewness = 0.

Example 2:
[1, 2, 3, 4, 10] -> right-skewed
skewness = 1.1384199576606167 > 0

Example 3:
[-2, 4, 5, 6, 7] -> the original notebook calculates its skewness using SciPy.

Why not square?
Squaring does not capture directional information.

Why cube?
1. It captures directional information.
2. For a symmetric distribution, negative and positive values cancel.
3. Cubing highlights extreme values in the data.

Syntax:
import scipy.stats as stats
stats.skew(data)

Kurtosis:
Kurtosis describes how peaked a distribution is compared with the Gaussian distribution. It is called the fourth moment.

Kurtosis = (1/n) * sum((x_bar - xi)**4) / sd**4

There are two types of kurtosis:
1. Normal kurtosis
2. Excess kurtosis / Fisher

fisher=True -> excess kurtosis
fisher=False -> normal kurtosis

Excess kurtosis = Normal kurtosis - 3
For a Gaussian distribution, normal kurtosis = 3.

Kurtosis = 0 -> Gaussian distribution (using excess kurtosis)
Kurtosis > 0 -> distribution is more peaked than the Gaussian distribution
Kurtosis < 0 -> distribution is less peaked than the Gaussian distribution

If skewness = 0 and kurtosis = 0, this is a strong indication that the distribution is Gaussian, but it is not guaranteed.

Data -> standardization -> mean = 0, sd = 1

Syntax:
import scipy.stats
stats.kurtosis(data)
"""

import numpy as np
import seaborn as sns

data = np.array([1, 2, 3, 4, 5])
sns.distplot(data)

data1 = np.array([1, 2, 3, 4, 10])
sns.distplot(data1)

import scipy.stats as stats
stats.skew(data1)

data3 = np.array([-2, 4, 5, 6, 7])
sns.distplot(data3)

stats.skew(data3)
