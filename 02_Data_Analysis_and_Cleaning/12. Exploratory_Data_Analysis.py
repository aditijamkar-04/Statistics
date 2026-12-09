
"""
Statistics Practice
Source notebook: 4. Data Visualization, EDA, Univariate Analysis.ipynb

Date: 26th October 2026

EDA - Exploratory Data Analysis

- We call it exploratory because we don't know anything
  about the dataset before doing the analysis.

- We are doing 2D and 3D plotting along with statistical
  techniques and mathematics (linear algebra).

Types of EDA:

1. Univariate Analysis:
   - When we perform analysis on a single column.

2. Bivariate Analysis:
   - When we perform analysis on two columns.

3. Multivariate Analysis:
   - When we perform analysis on more than two columns.

Problem Statement:
1. Regression
2. Classification

df.describe():
- It only works on numerical columns.
- It gives all descriptive statistical measures.

Balanced vs Imbalanced Dataset:

- In real time, we will never get a balanced dataset.
- Example: Rare diseases such as cancer.
- All real-time data is naturally imbalanced.

If the dataset is imbalanced, there are multiple
techniques to make it balanced:

1. Undersampling
2. Oversampling
3. Class weight techniques
4. SMOTE
5. Use the right evaluation metric.
6. VAE etc.

Distribution Plot:

- sns.distplot():
  Distribution plot is called theoretical PDF.
- It is a combination of histogram and KDE
  (Kernel Density Estimation).

Example:
age_data = [7, 8, 23, 10, 15, 17, 19, 22, 24, 27, 29,
            30, 34, 38, 35, 40, 44, 47, 48]

Histogram:
- X-axis ---> bins ---> interval ---> range
- By default, bins are decided by Matplotlib and Seaborn.

Example intervals:

5-20  ---> count
21-30 --->
31-40 --->
41-50 --->

The smoothing curve on the histogram is called KDE.

NumPy statistical functions:

np.median()
np.percentile(data, 90)
np.std()
"""

import pandas as pd


"""
Load Iris dataset.
"""

df = pd.read_csv("Datasets/iris.csv")
print(df)


"""
Display dataset columns.
"""

print(df.columns)


"""
Display first five records.
"""

print(df.head(5))


"""
Display last five records.
"""

print(df.tail(5))


"""
Display five random records.
"""

print(df.sample(5))


"""
Display number of rows and columns.
"""

print(df.shape)


"""
Display dataset information.
"""

df.info()


"""
Check missing values in each column.
"""

print(df.isnull().sum())


"""
Check duplicate records.
"""

print(df.duplicated().sum())


"""
Remove duplicate records.
"""

df = df.drop_duplicates()


"""
Check duplicate records again.
"""

print(df.duplicated().sum())


"""
Display descriptive statistics.
Only works on numerical columns.
"""

print(df.describe())


"""
Display column names.
"""

print(df.columns)
