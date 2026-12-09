
"""
Statistics Practice

Source notebook: 8. Test dataset.ipynb

Topics:
- Heating and Electrical Analysis
- Floor Area Analysis
- Bathroom Features
- Kitchen and Room Analysis
- Fireplace Analysis
- Missing Value Handling
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


"""
Load Ames Housing Dataset and perform initial cleaning.
"""

df = pd.read_csv("Datasets/AmesHousing.csv")

df.drop(columns=["Order"], inplace=True)


"""
Heating Analysis
"""

print(df["Heating"].isnull().sum())


"""
Heating Quality Analysis
"""

print(df["Heating QC"].isnull().sum())


"""
Central Air Analysis
"""

print(df["Central Air"].isnull().sum())


"""
Electrical Analysis
"""

print(df["Electrical"].unique())

print(df["Electrical"].isnull().sum())

print(df["Electrical"].value_counts())


"""
Fill missing Electrical values with mode.
"""

df["Electrical"].fillna(df["Electrical"].mode()[0], inplace=True)

print(df["Electrical"].unique())


"""
First Floor Square Feet Analysis
"""

print(df["1st Flr SF"].isnull().sum())


"""
Second Floor Square Feet Analysis
"""

print(df["2nd Flr SF"].isnull().sum())


"""
Low Quality Finished Square Feet Analysis
"""

print(df["Low Qual Fin SF"].isnull().sum())


"""
Ground Living Area Analysis
"""

print(df["Gr Liv Area"].isnull().sum())


"""
Basement Full Bathroom Analysis
"""

print(df["Bsmt Full Bath"].isnull().sum())


"""
Fill missing Basement Full Bathroom values with 0.
"""

df["Bsmt Full Bath"] = df["Bsmt Full Bath"].fillna(0)

print(df["Bsmt Full Bath"].isnull().sum())


"""
Basement Half Bathroom Analysis
"""

print(df["Bsmt Half Bath"].isnull().sum())

print(df["Bsmt Half Bath"].unique())


"""
Fill missing Basement Half Bathroom values with 0.
"""

df["Bsmt Half Bath"] = df["Bsmt Half Bath"].fillna(0)


"""
Convert Basement Half Bathroom into integer type.
"""

df["Bsmt Half Bath"] = df["Bsmt Half Bath"].astype(int)

print(df["Bsmt Half Bath"].unique())


"""
Half Bathroom Analysis
"""

print(df["Half Bath"].isnull().sum())


"""
Full Bathroom Analysis
"""

print(df["Full Bath"].isnull().sum())


"""
Bedroom Above Ground Analysis
"""

print(df["Bedroom AbvGr"].isnull().sum())


"""
Kitchen Above Ground Analysis
"""

print(df["Kitchen AbvGr"].isnull().sum())


"""
Kitchen Quality Analysis
"""

print(df["Kitchen Qual"].isnull().sum())


"""
Total Rooms Above Ground Analysis
"""

print(df["TotRms AbvGrd"].isnull().sum())


"""
Functional Analysis
"""

print(df["Functional"].isnull().sum())


"""
Fireplaces Analysis
"""

print(df["Fireplaces"].isnull().sum())


"""
Fireplace Quality Analysis
"""

print(df["Fireplace Qu"].isnull().sum())

print(df["Fireplace Qu"].unique())

print(df["Fireplace Qu"].value_counts())


"""
Replace missing Fireplace Quality values with No Fireplace.
"""

df["Fireplace Qu"] = df["Fireplace Qu"].replace(
    np.nan, "No Fireplace"
)

print(df["Fireplace Qu"].isnull().sum())
