
"""
Statistics Practice

Source notebook: 8. Test dataset.ipynb

Topics:
- Garage Analysis
- Garage Missing Value Handling
- Outdoor Features
- Pool and Fence Analysis
- Miscellaneous Features
- Sale Analysis
- Descriptive Statistics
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
Garage Type Analysis
"""

print(df["Garage Type"].isnull().sum())

print(df["Garage Type"].unique())


"""
Garage Cars Analysis
"""

print(df["Garage Cars"].value_counts())


"""
Replace missing Garage Type values with No Garage.
"""

df["Garage Type"] = df["Garage Type"].replace(np.nan, "No Garage")

print(df["Garage Type"].isnull().sum())

print(df["Garage Type"].unique())


"""
Garage Year Built Analysis
"""

print(df["Garage Yr Blt"].isnull().sum())

print(df["Garage Yr Blt"].unique())


"""
Replace incorrect Garage Year Built value.
"""

df["Garage Yr Blt"] = df["Garage Yr Blt"].replace(2207, 2007)

print(df["Garage Yr Blt"].isnull().sum())


"""
Convert Garage Year Built into nullable integer type.
"""

df["Garage Yr Blt"] = df["Garage Yr Blt"].astype("Int64")

print(df["Garage Yr Blt"].isnull().sum())

print(df["Garage Yr Blt"].unique())

print(df["Garage Yr Blt"].value_counts())


"""
Fill missing Garage Year Built values with 0.
"""

df["Garage Yr Blt"] = df["Garage Yr Blt"].fillna(0)

print(df["Garage Yr Blt"].isnull().sum())


"""
Garage Finish Analysis
"""

print(df["Garage Finish"].isnull().sum())

print(df["Garage Finish"].unique())

print(df["Garage Finish"].value_counts())


"""
Replace missing Garage Finish values with No Garage.
"""

df["Garage Finish"] = df["Garage Finish"].replace(np.nan, "No Garage")

print(df["Garage Finish"].isnull().sum())


"""
Garage Cars Analysis
"""

print(df["Garage Cars"].isnull().sum())

print(df["Garage Cars"].unique())


"""
Count zero Garage Cars values.
"""

print((df["Garage Cars"] == 0).sum())


"""
Count negative Garage Cars values.
"""

print((df["Garage Cars"] < 0).sum())


"""
Replace missing Garage Cars values with 0.
"""

df["Garage Cars"] = df["Garage Cars"].replace(np.nan, 0)

df["Garage Cars"] = df["Garage Cars"].astype(int)

print(df["Garage Cars"].isnull().sum())

print(df["Garage Cars"].unique())


"""
Garage Area Analysis
"""

print(df["Garage Area"].isnull().sum())

print(df["Garage Area"].unique())


"""
Replace missing Garage Area values with 0.
"""

df["Garage Area"] = df["Garage Area"].replace(np.nan, 0)

df["Garage Area"] = df["Garage Area"].astype("Int64")

print(df["Garage Area"].isnull().sum())

print(df["Garage Area"].unique())


"""
Garage Quality Analysis
"""

print(df["Garage Qual"].isnull().sum())

print(df["Garage Qual"].unique())


"""
Replace missing Garage Quality values with No Garage.
"""

df["Garage Qual"] = df["Garage Qual"].replace(np.nan, "No Garage")

print(df["Garage Qual"].isnull().sum())


"""
Garage Condition Analysis
"""

print(df["Garage Cond"].isnull().sum())

print(df["Garage Cond"].unique())

print(df["Garage Cond"].value_counts())


"""
Replace missing Garage Condition values with No Garage.
"""

df["Garage Cond"] = df["Garage Cond"].replace(np.nan, "No Garage")

print(df["Garage Cond"].isnull().sum())


"""
Paved Drive Analysis
"""

print(df["Paved Drive"].isnull().sum())

print(df["Paved Drive"].value_counts())


"""
Wood Deck Square Feet Analysis
"""

print(df["Wood Deck SF"].isnull().sum())

print(df["Wood Deck SF"].unique())

print(df["Wood Deck SF"].value_counts())


"""
Open Porch Square Feet Analysis
"""

print(df["Open Porch SF"].isnull().sum())

print(df["Open Porch SF"].value_counts())

print(df["Open Porch SF"].unique())


"""
Enclosed Porch Analysis
"""

print(df["Enclosed Porch"].isnull().sum())

print(df["Enclosed Porch"].value_counts())


"""
Three Season Porch Analysis
"""

print(df["3Ssn Porch"].isnull().sum())

print(df["3Ssn Porch"].value_counts())


"""
Screen Porch Analysis
"""

print(df["Screen Porch"].isnull().sum())

print(df["Screen Porch"].unique())


"""
Pool Area Analysis
"""

print(df["Pool Area"].isnull().sum())

print(df["Pool Area"].unique())


"""
Pool Quality Analysis
"""

print(df["Pool QC"].isnull().sum())

print(df["Pool QC"].unique())

print(df["Pool QC"].value_counts())


"""
Replace missing Pool Quality values with No Pool.
"""

df["Pool QC"] = df["Pool QC"].replace(np.nan, "No Pool")

print(df["Pool QC"].isnull().sum())


"""
Fence Analysis
"""

print(df["Fence"].isnull().sum())

print(df["Fence"].unique())

print(df["Fence"].value_counts())


"""
Replace missing Fence values with No Fence.
"""

df["Fence"] = df["Fence"].replace(np.nan, "No Fence")

print(df["Fence"].isnull().sum())


"""
Miscellaneous Feature Analysis
"""

print(df["Misc Feature"].isnull().sum())

print(df["Misc Feature"].unique())

print(df["Misc Feature"].value_counts())


"""
Replace missing Misc Feature values with None.
"""

df["Misc Feature"] = df["Misc Feature"].replace(np.nan, "None")

print(df["Misc Feature"].isnull().sum())

print(df["Misc Feature"].unique())


"""
Miscellaneous Value Analysis
"""

print(df["Misc Val"].isnull().sum())

print(df["Misc Val"].unique())


"""
Month Sold Analysis
"""

print(df["Mo Sold"].isnull().sum())

print(df["Mo Sold"].unique())


"""
Year Sold Analysis
"""

print(df["Yr Sold"].isnull().sum())

print(df["Yr Sold"].unique())


"""
Sale Type Analysis
"""

print(df["Sale Type"].isnull().sum())

print(df["Sale Type"].unique())


"""
Sale Condition Analysis
"""

print(df["Sale Condition"].isnull().sum())

print(df["Sale Condition"].unique())


"""
Sale Price Analysis
"""

print(df["SalePrice"].isnull().sum())

print(df["SalePrice"].unique())

print(df["SalePrice"].value_counts())


"""
Display dataset columns.
"""

print(df.columns)


"""
Generate descriptive statistics.
"""

print(df.describe())


"""
Display final dataset.
"""

print(df)
