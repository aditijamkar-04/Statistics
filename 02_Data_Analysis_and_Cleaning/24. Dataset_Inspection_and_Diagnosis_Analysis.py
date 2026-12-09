
"""
Statistics Practice
Source notebook: 9. EDA.ipynb

Topic: Dataset Inspection and Diagnosis Analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


"""Dataset Loading"""

df = pd.read_csv("Datasets/breast-cancer.csv")
df


"""Dataset Inspection"""

df.columns

df.isnull().sum()

df.duplicated().sum()

df.info()


"""Drop Unnecessary Column"""

df.drop(columns=["id"], inplace=True)
df


"""Univariate Analysis"""


"""Column Information"""

df.columns


"""Diagnosis Distribution"""

df["diagnosis"].value_counts(normalize=True)

df["diagnosis"].value_counts().plot(kind="bar")
plt.show()
