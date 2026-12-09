
"""
Statistics Practice
Source notebook: 7. EDA.ipynb

Date: 30th October 2026

Topics:
- Data Manipulation
- Data Cleaning
- Exploratory Data Analysis
- Manufacturer Cleaning
- Model Cleaning
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


"""
Load Unclean Used Cars Dataset.
"""

df = pd.read_csv("Datasets/unclean_used_cars.csv")
print(df)


"""
Display dataset columns.
"""

print(df.columns)


"""
Drop unnecessary Listing ID column.
"""

df.drop(columns=["Listing ID"], inplace=True)
print(df)


"""
Check duplicate records.
"""

print(df.duplicated().sum())


"""
Remove duplicate records.
"""

df = df.drop_duplicates()
print(df)


"""
Manufacturer Analysis
"""

print(df["Manufacturer"].value_counts())


"""
Remove leading and trailing spaces from Manufacturer
and replace TOYOTA with Toyota.
"""

df["Manufacturer"] = df["Manufacturer"].str.strip().replace({
    "TOYOTA": "Toyota"
})

print(df["Manufacturer"].value_counts())


"""
Display unique Manufacturer values.
"""

print(df["Manufacturer"].unique())


"""
Handle missing Manufacturer values.
Replace missing values with unknown.
"""

df["Manufacturer"] = df["Manufacturer"].fillna("unknown")

print(df["Manufacturer"].unique())


"""
Visualize Manufacturer value counts.
"""

df["Manufacturer"].value_counts().plot(kind="bar")
plt.show()


"""
Display dataset columns.
"""

print(df.columns)


"""
Model Analysis
"""

print(df["Model"].value_counts())


"""
Display unique Model values.
"""

print(df["Model"].unique())


"""
Handle missing Model values.
Replace missing values with unknown.
"""

df["Model"] = df["Model"].fillna("unknown")

print(df["Model"].unique())


"""
Visualize Model value counts.
"""

df["Model"].value_counts().plot(kind="bar")
plt.show()


"""
Display dataset columns.
"""

print(df.columns)
