
"""
Statistics Practice
Source notebook: 7. EDA.ipynb

Topics:
- Year Data Cleaning
- Handling Invalid Values
- Missing Value Handling
- Price Data Cleaning
- Data Type Conversion
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


"""
Load dataset and perform initial cleaning.
"""

df = pd.read_csv("Datasets/unclean_used_cars.csv")

df.drop(columns=["Listing ID"], inplace=True)
df = df.drop_duplicates()


"""
Year Column Analysis
"""

print(df["Year"].unique())

print(df["Year"].value_counts())


"""
Remove rows where Year is unknown.
"""

df = df[df["Year"] != "unknown"]

print(df["Year"].value_counts())
print(df["Year"].unique())


"""
Remove rows where Year is unknown again.
Original notebook contains this repeated operation.
"""

df = df[df["Year"] != "unknown"]

print(df["Year"].unique())


"""
Define a function to validate Year values.
"""

def fun(x):
    try:
        if int(x) > 1900:
            return x
    except ValueError:
        return np.nan


"""
Apply function to Year column.
"""

df["new_year"] = df["Year"].apply(fun)

print(df["new_year"].unique())


"""
Drop temporary new_year column.
"""

df.drop(columns=["new_year"], inplace=True)


"""
Check whether a string contains only digits.
"""

x = "nan"

print(x.isdigit())


"""
Display dataset information.
"""

df.info()


"""
Define another function to check numeric Year values.
"""

def fun1(x):
    if str(x).isdigit():
        return x
    else:
        return np.nan


"""
Apply fun1 to Year column.
"""

df["new_year"] = df["Year"].apply(fun1)

print(df["new_year"].unique())


"""
Drop temporary new_year column.
"""

df.drop(columns=["new_year"], inplace=True)


"""
Display columns and unique Year values.
"""

print(df.columns)
print(df["Year"].unique())


"""
Remove .0 from Year values.
"""

df["Year"] = df["Year"].str.replace(".0", "")


"""
Validate Year values again.
"""

def fun(x):
    try:
        if int(x) > 1900:
            return x
    except ValueError:
        return np.nan


df["new_year"] = df["Year"].apply(fun)

print(df["new_year"].unique())


"""
Define a function to handle None values.
"""

def none_fun(x):
    if x == None:
        return np.nan


"""
Apply none_fun to new_year column.
"""

df["new_year"] = df["new_year"].apply(none_fun)

print(df["new_year"].unique())


"""
Drop temporary new_year column.
"""

df.drop(columns=["new_year"], inplace=True)


"""
Replace None values with NaN using lambda function.
"""

df["new_year"] = df["Year"].apply(
    lambda x: np.nan if x == None else x
)

print(df["new_year"].unique())


"""
Display dataset information.
"""

df.info()


"""
Filter Year values below 2035.
"""

df = df[df["new_year"] < "2035"]

print(df)


"""
Check Year value counts.
"""

print(df["new_year"].value_counts())


"""
Display dataset information.
"""

df.info()


"""
Count missing values in new_year.
"""

print(df["new_year"].isnull().sum())


"""
Display dataset columns.
"""

print(df.columns)


"""
Price Column Analysis
"""

print(df["Price"].value_counts())


"""
Count missing Price values.
"""

print(df["Price"].isnull().sum())


"""
Remove .0 from Price values.
"""

df["Price"] = df["Price"].str.replace(".0", "")

print(df["Price"].unique())


"""
Remove Rs. prefix from Price values.
"""

df["Price"] = df["Price"].str.replace("Rs. ", "")

print(df["Price"].unique())


"""
Remove commas from Price values.
"""

df["Price"] = df["Price"].str.replace(",", "")

print(df["Price"].unique())


"""
Convert Price values into numeric format.

Original notebook uses errors="".
This argument is invalid in pandas.
The original line is preserved below as a note.
"""

"""
Original code:
df["dummy"] = pd.to_numeric(df["Price"], errors="")
"""


"""
Display Price value counts.
"""

print(df["Price"].value_counts())
