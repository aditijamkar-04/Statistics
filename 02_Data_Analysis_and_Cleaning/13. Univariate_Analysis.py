
"""
Statistics Practice
Source notebook: 4. Data Visualization, EDA, Univariate Analysis.ipynb

Topic: Univariate Analysis

Univariate Analysis:
- Analysis performed on a single column.

Target Column Distribution:

value_counts():
- It gives the count of each unique category.

value_counts(normalize=True):
- It gives the proportion of each unique category.

Distribution Plot:
- sns.distplot() was used in the original notebook.
- It combines histogram and KDE (Kernel Density Estimation).

Skewness:
- Measures the asymmetry of a distribution.

Kurtosis:
- Measures the tail behaviour of a distribution.

Q-Q Plot:
- Used to compare the distribution of data with a
  theoretical distribution.

CLT - Central Limit Theorem:
- Repeatedly draw samples from the population.
- Calculate the mean of each sample.
- Store the sample means.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import scipy.stats as stats
import matplotlib.pyplot as plt


"""
Load Iris dataset.
"""

df = pd.read_csv("Datasets/iris.csv")


"""
Display target column distribution.
"""

print(df["species"].value_counts())


"""
Dataset is almost highly balanced.
But in real time, we will never get a balanced dataset.
"""

df["species"].value_counts().plot(kind="bar")
plt.show()


"""
Display normalized target distribution.
"""

print(df["species"].value_counts(normalize=True))


"""
Display distribution plot of sepal_length.

Original notebook used sns.distplot().
"""

sns.histplot(df["sepal_length"], kde=True)
plt.show()


"""
Calculate skewness.
"""

print(stats.skew(df["sepal_length"]))


"""
Calculate kurtosis.
"""

print(stats.kurtosis(df["sepal_length"]))


"""
Generate Q-Q plot.
"""

stats.probplot(df["sepal_length"], dist="norm", plot=plt)
plt.show()


"""
Central Limit Theorem function.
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


"""
Generate sample means using CLT.
"""

data = df["sepal_length"]
no_of_samples = 1000
sample_size = 30

result = CLT(data, no_of_samples, sample_size)


"""
Display distribution of sample means.
"""

sns.histplot(result, kde=True)
plt.show()


"""
Calculate average sepal and petal measurements
for Setosa, Versicolor and Virginica.
"""

setosa = df[df["species"] == "Setosa"]
versicolor = df[df["species"] == "Versicolor"]
virginica = df[df["species"] == "Virginica"]


"""
Display Setosa columns.
"""

print(setosa.columns)


"""
Calculate average sepal length.
"""

avg_setosa_SL = np.mean(setosa["sepal_length"])
avg_versicolor_SL = np.mean(versicolor["sepal_length"])
avg_virginica_SL = np.mean(virginica["sepal_length"])


"""
Calculate average sepal width.
"""

avg_setosa_SW = np.mean(setosa["sepal_width"])
avg_versicolor_SW = np.mean(versicolor["sepal_width"])
avg_virginica_SW = np.mean(virginica["sepal_width"])


"""
Calculate average petal length.
"""

avg_setosa_PL = np.mean(setosa["petal_length"])
avg_versicolor_PL = np.mean(versicolor["petal_length"])
avg_virginica_PL = np.mean(virginica["petal_length"])


"""
Calculate average petal width.
"""

avg_setosa_PW = np.mean(setosa["petal_width"])
avg_versicolor_PW = np.mean(versicolor["petal_width"])
avg_virginica_PW = np.mean(virginica["petal_width"])


"""
Create descriptive statistics dictionary.
Original notebook content is preserved.
"""

descriptive_stats = {
    "satosa": ["SL", "SW", "PL", "PW"],
    "versicolor": ["SL", "SW", "PL", "PW"],
    "virginica": ["SL", "SW", "PL", "PW"]
}

print(descriptive_stats)
