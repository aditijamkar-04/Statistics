
"""
Statistics Practice
Source notebook: 14. Hypothesis, KS test, Chi, Permutation, Proportional_sampling.ipynb

Topic: Chi-Square Test using Titanic Dataset
"""

import numpy as np
import pandas as pd

from scipy.stats import chi2_contingency


"""1. Load Titanic Dataset

The Titanic dataset contains information about passengers.

We will analyze the relationship between:

Pclass:
Passenger Class (1, 2, 3)

Survived:
0 = Not Survived
1 = Survived

Objective:

Check whether Passenger Class and Survival
are significantly associated.
"""


df = pd.read_csv("Datasets/train.csv")

print(df)


"""2. Dataset Inspection"""

print("Dataset Columns:")
print(df.columns)

print("Survived Unique Values:")
print(df["Survived"].unique())

print("Passenger Class Unique Values:")
print(df["Pclass"].unique())


"""3. Select Required Columns

We only need Pclass and Survived
for this Chi-Square analysis.

dropna() removes rows containing missing values
in these selected columns.
"""


df1 = df[["Pclass", "Survived"]].dropna()

print(type(df1))

print(df1)


"""4. Count Survived Passengers in Each Class

We calculate the number of passengers who survived
in each passenger class.

Class 1:
Survived = 1 and Pclass = 1

Class 2:
Survived = 1 and Pclass = 2

Class 3:
Survived = 1 and Pclass = 3
"""


survived = [
    len(df1[
        (df1["Survived"] == 1) &
        (df1["Pclass"] == 1)
    ]),

    len(df1[
        (df1["Survived"] == 1) &
        (df1["Pclass"] == 2)
    ]),

    len(df1[
        (df1["Survived"] == 1) &
        (df1["Pclass"] == 3)
    ])
]

print("Survived Passengers:", survived)


"""5. Count Passengers Who Did Not Survive

Survived = 0 means the passenger did not survive.

We calculate the count for each passenger class.
"""


not_survived = [
    len(df1[
        (df1["Survived"] == 0) &
        (df1["Pclass"] == 1)
    ]),

    len(df1[
        (df1["Survived"] == 0) &
        (df1["Pclass"] == 2)
    ]),

    len(df1[
        (df1["Survived"] == 0) &
        (df1["Pclass"] == 3)
    ])
]

print("Passengers Who Did Not Survive:", not_survived)


"""6. Create Observed Contingency Matrix

Rows:

Row 1 = Not Survived
Row 2 = Survived

Columns:

Column 1 = Pclass 1
Column 2 = Pclass 2
Column 3 = Pclass 3

Observed Matrix:

[
    [Not Survived Class 1, Not Survived Class 2,
     Not Survived Class 3],

    [Survived Class 1, Survived Class 2,
     Survived Class 3]
]
"""


observed_matrix = np.array([
    not_survived,
    survived
])

print("Observed Contingency Matrix:")
print(observed_matrix)


"""7. Calculate Chi-Square Test

chi2_contingency() returns:

1. Chi-Square Statistic
2. P-value
3. Degrees of Freedom
4. Expected Frequencies

The default correction=True applies Yates'
continuity correction for a 2 x 2 table.

Our matrix is 2 x 3, so Yates' correction
does not apply.
"""


chi_square, p_value, dof, expected = chi2_contingency(
    observed_matrix
)

print("Chi-Square Statistic:", chi_square)

print("P-value:", p_value)

print("Degrees of Freedom:", dof)

print("Expected Frequencies:")
print(expected)


"""8. Interpret Chi-Square Test Result

H0:

Passenger Class and Survival are independent.

H1:

Passenger Class and Survival are associated.

Significance Level:

alpha = 0.05

Decision:

If p-value > 0.05:
Fail to reject H0.

If p-value <= 0.05:
Reject H0.
"""


alpha = 0.05

if p_value > alpha:
    print("Fail to reject H0")
    print("There is insufficient evidence of an association.")
else:
    print("Reject H0")
    print("There is a significant association between Pclass and Survival.")


"""9. Inspect Passenger Names

The original notebook also explores the Name column.

unique() returns the unique passenger names.

value_counts().sum() gives the total number
of non-null name entries.
"""


print("Unique Passenger Names:")
print(df["Name"].unique())

print("Total Name Entries:")
print(df["Name"].value_counts().sum())


"""10. Create Contingency Matrix Using crosstab()

pandas.crosstab() creates a frequency table
for categorical variables.

Rows = Survived

Columns = Pclass
"""


observed_matrix_crosstab = pd.crosstab(
    df1["Survived"],
    df1["Pclass"]
)

print("Contingency Matrix:")
print(observed_matrix_crosstab)


"""11. Custom Chi-Square Test Function

This function accepts an observed contingency matrix
and performs the Chi-Square Test of Independence.

It returns:

Chi-Square Statistic
P-value
Degrees of Freedom
Expected Frequencies
"""


def chi_square_test(observed_matrix):

    observed_matrix = np.asarray(observed_matrix)

    if observed_matrix.ndim != 2:
        raise ValueError("Input must be a two-dimensional matrix.")

    if observed_matrix.shape[0] < 2 or observed_matrix.shape[1] < 2:
        raise ValueError("Matrix must have at least 2 rows and 2 columns.")

    if np.any(observed_matrix < 0):
        raise ValueError("Observed frequencies cannot be negative.")

    if not np.all(np.equal(observed_matrix, np.floor(observed_matrix))):
        raise ValueError("Observed frequencies must be whole numbers.")

    chi_square, p_value, dof, expected = chi2_contingency(
        observed_matrix
    )

    print("Chi-Square Statistic:", chi_square)

    print("P-value:", p_value)

    print("Degrees of Freedom:", dof)

    print("Expected Frequencies:")
    print(expected)

    return chi_square, p_value, dof, expected


"""12. Perform Custom Chi-Square Test"""

observed_matrix = np.array([
    not_survived,
    survived
])

chi_square_test(observed_matrix)


"""13. Row-Wise Sum

axis=1 calculates the sum across columns
for each row.

This gives the total number of passengers
in each survival category.
"""


print("Row-Wise Sum:")
print(np.sum(observed_matrix, axis=1))


"""14. Column-Wise Sum

axis=0 calculates the sum across rows
for each column.

This gives the total number of passengers
in each passenger class.
"""


print("Column-Wise Sum:")
print(np.sum(observed_matrix, axis=0))


"""15. Important Notes

1. Chi-Square Test is used for categorical variables.

2. Observed Matrix contains actual frequencies.

3. Expected Matrix contains frequencies expected
   under the assumption that variables are independent.

4. A small p-value provides evidence against H0.

5. A significant association does not prove causation.

6. chi2_contingency() calculates the expected frequencies
   automatically.

7. pd.crosstab() is a convenient way to create
   a contingency matrix.

8. The original notebook's expression:

   df[["Survived"], ["Name"]]

   is invalid pandas column selection syntax.

   Correct syntax for selecting both columns:

   df[["Survived", "Name"]]
"""
