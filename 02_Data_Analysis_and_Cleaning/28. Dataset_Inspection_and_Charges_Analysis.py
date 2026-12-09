
"""
Statistics Practice
Source notebook: 10.EDA.ipynb
Date: 2nd Oct 2026

Topic: Dataset Inspection and Charges Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


"""Dataset Loading"""

df = pd.read_csv("Datasets/insurance.csv")
df


"""Dataset Inspection"""

df.columns

df["age"].isnull().sum()

df["age"].duplicated().sum()

df = df.drop_duplicates()
df

df.info()

df.describe()

df.columns


"""Charges Distribution Analysis"""

sns.histplot(df["charges"], kde=True)
plt.show()

stats.skew(df["charges"])

stats.kurtosis(df["charges"])


"""Central Limit Theorem"""

"""
CLT function is referenced from the previous notebook.
The original notebook does not define it here.
"""

def CLT(data, no_of_samples, sample_size):
    result = []

    for i in range(no_of_samples):
        samples = np.random.choice(
            data,
            size=sample_size,
            replace=True
        )

        result.append(np.mean(samples))

    return np.array(result)


data3 = df["charges"]

no_of_samples = 1000
sample_size = 30

res3 = CLT(data3, no_of_samples, sample_size)


"""Distribution of Sample Means"""

sns.histplot(res3, kde=True)
plt.show()

stats.probplot(res3, dist="norm", plot=plt)
plt.show()


"""CDF Analysis"""

"""
Gaussian_CDF() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data3 = np.sort(res3)
cdf_values = Gaussian_CDF(data3)

plt.xlabel("charges")
plt.ylabel("cdf_values")
plt.title("CDF for GD")
plt.plot(data3, cdf_values)
plt.show()
"""


"""Empirical Rule Analysis"""

"""
Empirical_Rule() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data3 = np.sort(res3)
ans3 = Empirical_Rule(data3)

ans3
"""


"""Chebyshev's Inequality"""

"""
chebyshevs_inequality() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data3 = df["charges"]
k = 2

chebyshevs_inequality(data3, k)
"""
