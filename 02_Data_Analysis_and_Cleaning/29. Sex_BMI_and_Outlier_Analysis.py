
"""
Statistics Practice
Source notebook: 10.EDA.ipynb

Topic: Sex, BMI and Outlier Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


"""Dataset Loading"""

df = pd.read_csv("Datasets/insurance.csv")

df = df.drop_duplicates()


"""Sex Analysis"""

df.columns

df["sex"].value_counts()

df["sex"].value_counts().plot(kind="bar")
plt.show()

sns.boxplot(x=df["sex"], y=df["charges"], data=df)
plt.show()

sns.boxplot(x=df["charges"])
plt.show()


"""Outlier Detection using IQR"""

def outlier_handling(data):
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)

    IQR = Q3 - Q1

    LL = Q1 - 1.5 * IQR
    UL = Q3 + 1.5 * IQR

    return LL, UL


LL3, UL3 = outlier_handling(df["charges"])

LL3, UL3

df[df["charges"] > UL3].shape[0]


"""Charges Analysis by Sex"""

charges_male = df[df["sex"] == "male"]["charges"]

charges_female = df[df["sex"] == "female"]["charges"]

max(charges_male)

max(charges_female)


"""BMI Analysis"""

df.columns

df["bmi"].value_counts()

df["bmi"].isnull().sum()

sns.histplot(df["bmi"], kde=True)
plt.show()

stats.skew(df["bmi"])

stats.kurtosis(df["bmi"])

stats.probplot(df["bmi"], dist="norm", plot=plt)
plt.show()


"""BMI CDF Analysis"""

"""
Gaussian_CDF() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data4 = np.sort(df["bmi"])

cdf_values = Gaussian_CDF(data4)

plt.xlabel("bmi")
plt.ylabel("cdf_values")
plt.title("CDF for GD")

plt.plot(data4, cdf_values)
plt.show()
"""


"""BMI Empirical Rule Analysis"""

"""
Empirical_Rule() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data4 = np.sort(df["bmi"])

ans4 = Empirical_Rule(data4)

ans4
"""


"""BMI Chebyshev Analysis"""

"""
chebyshevs_inequality() is not defined in the original notebook.
Add its implementation before running this section.
"""

"""
data4 = df["bmi"]
k = 2

chebyshevs_inequality(data4, k)
"""


"""BMI Analysis by Sex"""

bmi_male = df[df["sex"] == "male"]["bmi"]

bmi_female = df[df["sex"] == "female"]["bmi"]

max(bmi_male)

max(bmi_female)
