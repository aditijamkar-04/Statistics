
"""
Statistics Practice

Source notebook: 8. Test dataset.ipynb

Topics:
- Dataset Inspection
- Basic Data Cleaning
- Duplicate and Missing Value Analysis
- Categorical Data Conversion
- Missing Value Imputation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


"""
Load Ames Housing Dataset.
"""

df = pd.read_csv("Datasets/AmesHousing.csv")
print(df)


"""
Display first five records.
"""

print(df.head())


"""
Display last five records.
"""

print(df.tail())


"""
Check dataset dimensions.
"""

print(df.shape)


"""
Display column names.
"""

print(df.columns)


"""
Order Column Analysis
"""

print(df["Order"].unique())

print(df["Order"].isnull().sum())

print(df["Order"].duplicated().sum())


"""
Drop Order column.
"""

df.drop(columns=["Order"], inplace=True)
print(df)


"""
PID Column Analysis
"""

print(df["PID"].unique())

print(df["PID"].isnull().sum())

print(df["PID"].duplicated().sum())


"""
MS SubClass Column Analysis
"""

print(df["MS SubClass"].isnull().sum())

"""
Original notebook:
df["MS SubClass"].value_counts

The original code does not call the value_counts method.
"""

df["MS SubClass"] = df["MS SubClass"].astype("category")


"""
MS Zoning Column Analysis
"""

print(df["MS Zoning"].isnull().sum())

"""
Original notebook:
df["MS Zoning"].value_counts

The original code does not call the value_counts method.
"""


"""
Lot Frontage Column Analysis
"""

print(df["Lot Frontage"].isnull().sum())

print(df["Lot Frontage"].unique())

print(df["Lot Frontage"].value_counts())


"""
Calculate mean Lot Frontage.
"""

mean_value = df["Lot Frontage"].mean()
print(mean_value)


"""
Fill missing Lot Frontage values with mean.
"""

df["Lot Frontage"] = df["Lot Frontage"].fillna(mean_value)

print(df["Lot Frontage"].isnull().sum())


"""
Round Lot Frontage values and convert to nullable integer type.
"""

df["Lot Frontage"] = df["Lot Frontage"].round(0).astype("Int64")

print(df["Lot Frontage"].unique())


"""
Lot Area Column Analysis
"""

print(df["Lot Area"].unique())

print(df["Lot Area"].isnull().sum())


"""
Street Column Analysis
"""

print(df["Street"].isnull().sum())

print(df["Street"].value_counts())


"""
Alley Column Analysis
"""

print(df["Alley"].isnull().sum())

print(df["Alley"].dtype)

print(df["Alley"].value_counts())


"""
Fill missing Alley values with No Alley.
"""

df["Alley"] = df["Alley"].fillna("No Alley")

print(df["Alley"].unique())
