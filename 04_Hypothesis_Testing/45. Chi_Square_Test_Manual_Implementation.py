
"""
Statistics Practice
Source notebook: 15. Chi square Test, Annova Test.ipynb

Topic: Chi-Square Test - Manual Implementation
Date: 20th November 2026
"""

import numpy as np
import pandas as pd


"""1. Chi-Square Test

Chi-Square Test is used to find whether there is
a significant association between two categorical variables.

It compares:

1. Observed Frequencies
2. Expected Frequencies

Steps:

1. Calculate row-wise sums.
2. Calculate column-wise sums.
3. Calculate grand total.
4. Calculate expected matrix.
5. Calculate Chi-Square statistic.
6. Calculate degrees of freedom.
7. Find critical value.
8. Make a statistical decision.
"""


"""2. Expected Matrix Formula

Expected Value = (Row Total * Column Total) / Grand Total

Each expected frequency is calculated using
its corresponding row and column totals.
"""


"""3. Chi-Square Test Statistic

Chi-Square = Sum of ((Observed - Expected)^2 / Expected)

Where:

O = Observed Frequency

E = Expected Frequency
"""


"""4. Degrees of Freedom

DOF = (Number of Rows - 1) *
      (Number of Columns - 1)
"""


"""5. Critical Value Dictionary

The following critical values are for
a 5% significance level.

Degrees of Freedom:

1  -> 3.841
2  -> 5.991
3  -> 7.815
4  -> 9.488
5  -> 11.070
6  -> 12.592
7  -> 14.067
8  -> 15.507
9  -> 16.919
10 -> 18.307
"""


def chi_square_test(observed_matrix, sig_level=0.05):

    observed_matrix = np.asarray(observed_matrix, dtype=float)

    if observed_matrix.ndim != 2:
        raise ValueError("Observed matrix must be two-dimensional.")

    no_of_rows, no_of_columns = observed_matrix.shape

    if no_of_rows < 2 or no_of_columns < 2:
        raise ValueError("Matrix must have at least 2 rows and 2 columns.")

    if np.any(observed_matrix < 0):
        raise ValueError("Observed frequencies cannot be negative.")

    if not np.all(np.isfinite(observed_matrix)):
        raise ValueError("Observed frequencies must be finite.")

    if np.any(observed_matrix != np.floor(observed_matrix)):
        raise ValueError("Observed frequencies must be whole numbers.")

    if np.any(np.sum(observed_matrix, axis=1) == 0):
        raise ValueError("Every row must have a positive total.")

    if np.any(np.sum(observed_matrix, axis=0) == 0):
        raise ValueError("Every column must have a positive total.")

    if not 0 < sig_level < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    """Step 1: Calculate Row Sums"""

    row_sums = []

    for i in range(no_of_rows):

        add_sum = 0

        for j in range(no_of_columns):

            add_sum += observed_matrix[i][j]

        row_sums.append(add_sum)

    print("Row Sums:", row_sums)


    """Step 2: Calculate Column Sums"""

    col_sums = []

    for j in range(no_of_columns):

        add_sum = 0

        for i in range(no_of_rows):

            add_sum += observed_matrix[i][j]

        col_sums.append(add_sum)

    print("Column Sums:", col_sums)


    """Step 3: Calculate Grand Total"""

    grand_sum = 0

    for i in range(no_of_rows):

        for j in range(no_of_columns):

            grand_sum += observed_matrix[i][j]

    print("Grand Total:", grand_sum)


    """Step 4: Calculate Expected Matrix"""

    expected_matrix = []

    for i in range(no_of_rows):

        row = []

        for j in range(no_of_columns):

            ans = (
                row_sums[i] * col_sums[j]
            ) / grand_sum

            row.append(ans)

        expected_matrix.append(row)

    expected_matrix = np.array(expected_matrix)

    print("Expected Matrix:")
    print(expected_matrix)


    """Step 5: Calculate Chi-Square Statistic"""

    chi_square = 0

    for i in range(no_of_rows):

        for j in range(no_of_columns):

            sq_diff = (
                observed_matrix[i][j] -
                expected_matrix[i][j]
            ) ** 2

            ans = sq_diff / expected_matrix[i][j]

            chi_square += ans

    print("Chi-Square Statistic:", chi_square)


    """Step 6: Calculate Degrees of Freedom"""

    dof = (no_of_rows - 1) * (no_of_columns - 1)

    print("Degrees of Freedom:", dof)


    """Step 7: Calculate Critical Value"""

    from scipy.stats import chi2

    critical_value = chi2.ppf(
        1 - sig_level,
        dof
    )

    print("Critical Value:", critical_value)


    """Step 8: Statistical Decision"""

    if chi_square > critical_value:

        print("Reject H0")

        print("There is evidence of a significant association.")

    else:

        print("Fail to reject H0")

        print("There is insufficient evidence of a significant association.")

    return chi_square, expected_matrix, dof, critical_value


"""6. Perform Chi-Square Test

Observed Matrix:

[[10, 20, 50],
 [20, 30, 40],
 [30, 20, 50]]
"""


observed_matrix = [
    [10, 20, 50],
    [20, 30, 40],
    [30, 20, 50]
]

sig_level = 0.05

result = chi_square_test(
    observed_matrix,
    sig_level
)


"""7. Important Points

1. Chi-Square Test is used for categorical data.

2. Observed matrix contains actual frequencies.

3. Expected matrix contains frequencies calculated
   under the assumption of independence.

4. Degrees of freedom depend on the number of rows
   and columns.

5. Critical value depends on significance level
   and degrees of freedom.

6. A significant result indicates association,
   not causation.

7. Expected frequencies should generally be
   sufficiently large for the Chi-Square approximation
   to be reliable.
"""
