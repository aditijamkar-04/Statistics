
"""
Statistics Practice
Source notebook: 6. Bivariate, Univariate Analysis.ipynb

Bivariate Analysis:
- Performing analysis on two columns.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


"""
Load statistics practice dataset.
"""

df = pd.read_csv("Datasets/statistics_practice.csv")
print(df)


"""
Display dataset columns.
"""

print(df.columns)


"""
Scatter plot between Age and Salary.
"""

plt.xlabel("Age")
plt.ylabel("Salary")

plt.scatter(df["Age"], df["Salary"])
plt.show()


"""
Observations from the original notebook:

- In most cases, if age increases, salary also increases.
- After 30 years, salary starts increasing.
"""


"""
Scatter plot using sample x and y arrays.
"""

x = np.array([1, 2, 3, 4, 5])
y = np.array([1, 2, 8, 10, 1000])

plt.scatter(x, y)
plt.show()


"""
Convert Age into categories.
"""

def age_cat(x):
    if x >= 18 and x <= 30:
        return "level 1"

    elif x > 30 and x <= 40:
        return "level 2"

    else:
        return "level 3"


"""
Create Age category column.
"""

df["Age_cat"] = df["Age"].apply(age_cat)

print(df["Age_cat"].value_counts())


"""
Box plot between Age categories and Salary.
"""

sns.boxplot(x=df["Age_cat"], y=df["Salary"], data=df)
plt.show()


"""
Box plot of Salary.
"""

sns.boxplot(x=df["Salary"])
plt.show()


"""
Average Salary of people whose Age is greater than 40.
"""

print(
    df[df["Age_cat"] == "level 3"]["Salary"].mean()
)


"""
Display dataset columns.
"""

print(df.columns)


"""
Scatter plot between Performance Score and Salary.
"""

plt.xlabel("Performance_Score")
plt.ylabel("Salary")

plt.scatter(
    df["Performance_Score"],
    df["Salary"]
)

plt.show()


"""
Original notebook observation:

- In many cases, as Performance Score increases,
  Salary also increases.
- Most data lies between Performance Score 70 and 80.
"""


"""
Convert Performance Score into categories.
"""

def per_cat(x):
    if x >= 50 and x <= 65:
        return "Low"

    elif x > 65 and x <= 80:
        return "Avg"

    else:
        return "High"


"""
Create Performance category column.
"""

df["per_cat"] = df["Performance_Score"].apply(per_cat)


"""
Box plot between Performance categories and Salary.
"""

sns.boxplot(x=df["per_cat"], y=df["Salary"], data=df)
plt.show()


"""
Display dataset columns.
"""

print(df.columns)


"""
Scatter plot between Experience Years and Salary.
"""

plt.xlabel("Experience_Years")
plt.ylabel("Salary")

plt.scatter(
    df["Experience_Years"],
    df["Salary"]
)

plt.show()


"""
Convert Experience Years into categories.

Original conditions are preserved exactly.
"""

def exp_cat(x):
    if x >= 10 and x <= 0:
        return "Less"

    elif x > 25 and x <= 10:
        return "Avg"

    else:
        return "More"


"""
Create Experience category column.
"""

df["exp_cat"] = df["Experience_Years"].apply(exp_cat)


"""
Box plot between Experience categories and Salary.
"""

sns.boxplot(x=df["exp_cat"], y=df["Salary"], data=df)
plt.show()


"""
Set Seaborn style and visualize Age vs Salary
based on Department.
"""

sns.set_style("whitegrid")

sns.FacetGrid(
    df,
    hue="Department",
    height=4
).map(
    plt.scatter,
    "Age",
    "Salary"
).add_legend()

plt.show()


"""
Box plot between Department and Salary.
"""

sns.boxplot(x=df["Department"], y=df["Salary"], data=df)
plt.show()


"""
Central Limit Theorem function.

Returns the average of all generated sample means.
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

    ans = np.array(result)

    return np.mean(ans)


"""
Calculate average sample Salary for Marketing department.
"""

data = df[df["Department"] == "Marketing"]["Salary"]

no_of_samples = 1000
sample_size = 30

data_avg_sal = CLT(data, no_of_samples, sample_size)

print(data_avg_sal)


"""
Box plot between Department and Salary.
"""

sns.boxplot(x=df["Department"], y=df["Salary"], data=df)
plt.show()


"""
Original notebook filters Marketing from Monthly_Hours
and Training_Hours columns.

These conditions are preserved as written.
"""

data = df[df["Monthly_Hours"] == "Marketing"]["Salary"]

no_of_samples = 1000
sample_size = 30

data_avg_sal = CLT(data, no_of_samples, sample_size)


data = df[df["Training_Hours"] == "Marketing"]["Salary"]

no_of_samples = 1000
sample_size = 30

data_avg_sal = CLT(data, no_of_samples, sample_size)

print(data_avg_sal)


"""
Box plot between Monthly Hours and Salary.
"""

sns.boxplot(x=df["Monthly_Hours"], y=df["Salary"], data=df)
plt.show()


"""
Box plot between Training Hours and Salary.
"""

sns.boxplot(x=df["Training_Hours"], y=df["Salary"], data=df)
plt.show()


"""
Scatter plot between Monthly Hours and Salary.
"""

plt.xlabel("Monthly_Hours")
plt.ylabel("Salary")

plt.scatter(
    df["Monthly_Hours"],
    df["Salary"]
)

plt.show()


"""
Scatter plot between Training Hours and Salary.
"""

plt.xlabel("Training_Hours")
plt.ylabel("Salary")

plt.scatter(
    df["Training_Hours"],
    df["Salary"]
)

plt.show()


"""
Original notebook defines exp_cat again.
Conditions are preserved exactly.
"""

def exp_cat(x):
    if x >= 10 and x <= 0:
        return "Less"

    elif x > 25 and x <= 10:
        return "Avg"

    else:
        return "More"


"""
Apply Experience category function to Training_Hours.
"""

df["exp_cat"] = df["Training_Hours"].apply(exp_cat)


"""
Box plot between Experience categories and Salary.
"""

sns.boxplot(x=df["exp_cat"], y=df["Salary"], data=df)
plt.show()
