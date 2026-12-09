
"""
Statistics Practice

Source notebook: 8. Test dataset.ipynb

Topics:
- Land and Property Analysis
- Categorical Feature Analysis
- Masonry Veneer Cleaning
- Basement Missing Value Handling
- Numerical Feature Imputation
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
Lot Shape Analysis
"""

print(df["Lot Shape"].unique())

print(df["Lot Shape"].isnull().sum())

print(df["Lot Shape"].value_counts())


"""
Land Contour Analysis
"""

print(df["Land Contour"].unique())

print(df["Land Contour"].isnull().sum())


"""
Display dataset columns.
"""

print(df.columns)


"""
Utilities Analysis
"""

print(df["Utilities"].unique())

print(df["Utilities"].isnull().sum())


"""
Lot Configuration Analysis
"""

print(df["Lot Config"].unique())

print(df["Lot Config"].isnull().sum())


"""
Land Slope Analysis
"""

print(df["Land Slope"].unique())

print(df["Land Slope"].isnull().sum())


"""
Neighborhood Analysis
"""

print(df["Neighborhood"].unique())

print(df["Neighborhood"].isnull().sum())


"""
Condition 1 Analysis
"""

print(df["Condition 1"].unique())

print(df["Condition 1"].isnull().sum())


"""
Condition 2 Analysis
"""

print(df["Condition 2"].unique())

print(df["Condition 2"].isnull().sum())


"""
Building Type Analysis
"""

print(df["Bldg Type"].unique())

print(df["Bldg Type"].isnull().sum())


"""
House Style Analysis
"""

print(df["House Style"].unique())

print(df["House Style"].isnull().sum())


"""
Overall Quality Analysis
"""

print(df["Overall Qual"].unique())

print(df["Overall Qual"].isnull().sum())

print(df["Overall Qual"].describe())


"""
Overall Condition Analysis
"""

print(df["Overall Cond"].isnull().sum())


"""
Year Built Analysis
"""

print(df["Year Built"].isnull().sum())


"""
Year Remodelled Analysis
"""

print(df["Year Remod/Add"].isnull().sum())


"""
Roof Style Analysis
"""

print(df["Roof Style"].isnull().sum())


"""
Roof Material Analysis
"""

print(df["Roof Matl"].isnull().sum())


"""
Exterior Analysis
"""

print(df["Exterior 1st"].isnull().sum())

print(df["Exterior 2nd"].isnull().sum())


"""
Masonry Veneer Type Analysis
"""

print(df["Mas Vnr Type"].isnull().sum())

"""
Original notebook:
df["Mas Vnr Type"].value_counts

The original code does not call the value_counts method.
"""

print(df["Mas Vnr Type"].unique())


"""
Fill missing Masonry Veneer Type values with None.
"""

df["Mas Vnr Type"] = df["Mas Vnr Type"].fillna("None")

print(df["Mas Vnr Type"].unique())


"""
Masonry Veneer Area Analysis
"""

print(df["Mas Vnr Area"].unique())

print(df["Mas Vnr Area"].isnull().sum())


"""
Fill missing Masonry Veneer Area values with 0.
"""

df["Mas Vnr Area"] = df["Mas Vnr Area"].fillna(0)

print(df["Mas Vnr Area"])


"""
Count zero values.
"""

print((df["Mas Vnr Area"] == 0).sum())


"""
Count negative values.
"""

print((df["Mas Vnr Area"] < 0).sum())

print(df["Mas Vnr Area"].unique())


"""
Exterior Quality Analysis
"""

print(df["Exter Qual"].unique())

print(df["Exter Qual"].isnull().sum())


"""
Exterior Condition Analysis
"""

print(df["Exter Cond"].isnull().sum())


"""
Foundation Analysis
"""

print(df["Foundation"].isnull().sum())


"""
Basement Quality Analysis
"""

print(df["Bsmt Qual"].isnull().sum())

print(df["Bsmt Qual"].unique())

print(df["Bsmt Qual"].value_counts())


"""
Fill missing Basement Quality values with No Basement.
"""

df["Bsmt Qual"] = df["Bsmt Qual"].fillna("No Basement")

print(df["Bsmt Qual"].unique())

print(df["Bsmt Qual"].isnull().sum())


"""
Basement Condition Analysis
"""

print(df["Bsmt Cond"].isnull().sum())


"""
Fill missing Basement Condition values with No Basement.
"""

df["Bsmt Cond"] = df["Bsmt Cond"].fillna("No Basement")

print(df["Bsmt Cond"].unique())

print(df["Bsmt Cond"].isnull().sum())


"""
Basement Exposure Analysis
"""

print(df["Bsmt Exposure"].isnull().sum())


"""
Fill missing Basement Exposure values with No Basement.
"""

df["Bsmt Exposure"] = df["Bsmt Exposure"].fillna("No Basement")

print(df["Bsmt Exposure"].unique())


"""
Basement Finished Type 1 Analysis
"""

print(df["BsmtFin Type 1"].isnull().sum())


"""
Fill missing Basement Finished Type 1 values.
"""

df["BsmtFin Type 1"] = df["BsmtFin Type 1"].fillna("No Basement")

print(df["BsmtFin Type 1"].isnull().sum())


"""
Basement Finished Square Feet 1 Analysis
"""

print(df["BsmtFin SF 1"].isnull().sum())


"""
Fill missing Basement Finished Square Feet 1 values with 0.
"""

df["BsmtFin SF 1"] = df["BsmtFin SF 1"].fillna(0)

print(df["BsmtFin SF 1"].isnull().sum())


"""
Basement Finished Square Feet 2 Analysis
"""

print(df["BsmtFin SF 2"].isnull().sum())


"""
Original notebook fills BsmtFin SF 2 using BsmtFin SF 1.
This original operation is preserved.
"""

df["BsmtFin SF 2"] = df["BsmtFin SF 1"].fillna(0)

print(df["BsmtFin SF 2"].isnull().sum())


"""
Basement Finished Type 2 Analysis
"""

print(df["BsmtFin Type 2"].isnull().sum())

print(df["BsmtFin Type 2"].unique())


"""
Fill missing Basement Finished Type 2 values with No Basement.
"""

df["BsmtFin Type 2"] = df["BsmtFin Type 2"].fillna("No Basement")

print(df["BsmtFin Type 2"].isnull().sum())


"""
Basement Unfinished Square Feet Analysis
"""

print(df["Bsmt Unf SF"].isnull().sum())


"""
Fill missing Basement Unfinished Square Feet values with 0.
"""

df["Bsmt Unf SF"] = df["Bsmt Unf SF"].fillna(0)

print(df["Bsmt Unf SF"].isnull().sum())


"""
Total Basement Square Feet Analysis
"""

print(df["Total Bsmt SF"].isnull().sum())

print(df["Total Bsmt SF"].value_counts())


"""
Fill missing Total Basement Square Feet values with 0.
"""

df["Total Bsmt SF"] = df["Total Bsmt SF"].fillna(0)

print(df["Total Bsmt SF"].isnull().sum())
