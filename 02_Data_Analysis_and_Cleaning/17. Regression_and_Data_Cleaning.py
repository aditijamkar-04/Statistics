
"""
Statistics Practice
Source notebook: 6. Bivariate, Univariate Analysis.ipynb

Regression Problem

Dataset:
Unclean Used Cars Dataset

Data Cleaning:
- Remove unnecessary columns.
- Check duplicate records.
- Calculate percentage of missing values.
- Analyze categorical column values.
"""

import numpy as np
import pandas as pd


"""
Load unclean used cars dataset.
"""

df1 = pd.read_csv("Datasets/unclean_used_cars.csv")
print(df1)


"""
Display dataset columns.
"""

print(df1.columns)


"""
Drop Listing ID column.
"""

df1.drop(columns=["Listing ID"], inplace=True)


"""
Display columns after dropping Listing ID.
"""

print(df1.columns)


"""
Check duplicate records.
"""

print(df1.duplicated().sum())


"""
Original notebook cell:

df1 = df1.drop

This is incomplete in the original notebook.
It is preserved here as a note instead of executing it.
"""


"""
Define dataset columns.
"""

columns = [
    "Manufacturer",
    "Model",
    "Year",
    "Price",
    "Kilometers Driven",
    "Fuel Type",
    "Transmission",
    "Owner",
    "Condition",
    "City",
    "Color"
]


"""
Calculate percentage of null values for each column.
"""

def percentage_of_null_values(columns):

    percentage_null_value_dict = {}

    for col in columns:

        null_values = df1[col].isnull().sum()

        percentage = (
            (null_values / df1.shape[0]) * 100
        ).round(3)

        percentage_null_value_dict[col] = percentage

    return percentage_null_value_dict


"""
Define columns for null value analysis.
"""

columns = [
    "Manufacturer",
    "Model",
    "Year",
    "Price",
    "Kilometers Driven",
    "Fuel Type",
    "Transmission",
    "Owner",
    "Condition",
    "City",
    "Color"
]


"""
Display percentage of null values.
"""

print(percentage_of_null_values(columns))


"""
Display dataset columns.
"""

print(df1.columns)


"""
Check Manufacturer value counts.
"""

print(df1["Manufacturer"].value_counts())


"""
Replace Manufacturer names.

Original notebook uses str.replace() with a dictionary.
"""

df1["Manufacturer"] = df1["Manufacturer"].replace({
    "Toyota": "toyota",
    "TOYOTA": "toyota"
})


"""
Display Manufacturer value counts after replacement.
"""

print(df1["Manufacturer"].value_counts())
