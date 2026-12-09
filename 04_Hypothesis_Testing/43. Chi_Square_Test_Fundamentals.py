
"""
Statistics Practice
Source notebook: 14. Hypothesis, KS test, Chi, Permutation, Proportional_sampling.ipynb

Topic: Chi-Square Test
Date: 19th November 2026
"""

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, chi2


"""1. Chi-Square Test

Chi-Square Test is a statistical test used to find
whether there is a significant association between
two categorical variables.

It makes decisions based on:

1. Observed Frequencies
2. Expected Frequencies

Example:

We want to check whether Gender is associated
with purchasing a product.

Variables:

Gender:
Male, Female

Purchase:
Purchased, Not Purchased

Chi-Square Test of Independence helps us determine
whether these categorical variables are associated.
"""


"""2. Coin Toss Example

Suppose we toss a fair coin 100 times.

Expected Frequencies:

Head = 50

Tail = 50

Observed Frequencies:

Head = 45

Tail = 55

We compare observed and expected frequencies
using the Chi-Square statistic.
"""


"""3. Observed Contingency Matrix

Suppose we have data of 200 customers.

                  Purchased   Not Purchased

Male                  40           60

Female                30           70

Observed Matrix:

[[40, 60],
 [30, 70]]
"""


"""4. Hypothesis

H0: There is no significant association between
    the two categorical variables.
    Both variables are independent.

H1: There is a significant association between
    the two categorical variables.
    Both variables are dependent.

Significance Level:

alpha = 0.05

Decision:

If p-value <= alpha:
Reject H0.

If p-value > alpha:
Fail to reject H0.
"""


"""5. Expected Frequency

Expected Frequency is calculated using:

Expected Value =
(Row Total * Column Total) / Grand Total

Observed Matrix:

                 Purchased   Not Purchased   Row Total

Male                 40           60             100

Female               30           70             100

Column Total         70          130             200

Expected Frequencies:

Male + Purchased:

E = (100 * 70) / 200 = 35

Male + Not Purchased:

E = (100 * 130) / 200 = 65

Female + Purchased:

E = (100 * 70) / 200 = 35

Female + Not Purchased:

E = (100 * 130) / 200 = 65

Expected Matrix:

[[35, 65],
 [35, 65]]
"""


"""6. Chi-Square Test Statistic

Chi-Square = Sum of ((Observed - Expected)^2 / Expected)

For every cell, calculate:

(O - E)^2 / E

Where:

O = Observed Frequency

E = Expected Frequency

Then add all the values.
"""


"""7. Manual Chi-Square Calculation"""

observed_matrix = np.array([
    [40, 60],
    [30, 70]
])

row_totals = np.sum(
    observed_matrix,
    axis=1,
    keepdims=True
)

column_totals = np.sum(
    observed_matrix,
    axis=0,
    keepdims=True
)

grand_total = np.sum(observed_matrix)

expected_matrix = (
    row_totals * column_totals
) / grand_total

print("Observed Matrix:")
print(observed_matrix)

print("Expected Matrix:")
print(expected_matrix)


chi_square_components = (
    (observed_matrix - expected_matrix) ** 2
) / expected_matrix

chi_square_statistic = np.sum(chi_square_components)

print("Chi-Square Components:")
print(chi_square_components)

print("Chi-Square Statistic:")
print(chi_square_statistic)


"""8. Degrees of Freedom

Degrees of Freedom:

DOF = (Number of Rows - 1) *
      (Number of Columns - 1)

For a 2 x 2 contingency matrix:

DOF = (2 - 1) * (2 - 1)

DOF = 1
"""


degrees_of_freedom = (
    (observed_matrix.shape[0] - 1) *
    (observed_matrix.shape[1] - 1)
)

print("Degrees of Freedom:", degrees_of_freedom)


"""9. Critical Value Method

For:

Significance Level = 0.05

Degrees of Freedom = 1

Critical Value is approximately 3.841.

If Chi-Square Statistic > Critical Value:
Reject H0.

Otherwise:
Fail to reject H0.
"""


alpha = 0.05

critical_value = chi2.ppf(
    1 - alpha,
    degrees_of_freedom
)

print("Critical Value:", critical_value)

if chi_square_statistic > critical_value:
    print("Reject H0")
    print("There is evidence of an association.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of an association.")


"""10. Calculate P-value Using SciPy"""

chi_square_statistic, p_value = chi2.sf(
    chi_square_statistic,
    degrees_of_freedom
), None

print("P-value:", chi_square_statistic)


"""11. Perform Chi-Square Test Using chi2_contingency

Syntax:

chi_square, p_value, dof, expected =
    chi2_contingency(observed_matrix)

The function returns:

1. Chi-Square Statistic
2. P-value
3. Degrees of Freedom
4. Expected Frequencies
"""


chi_square_value, p_value, dof, expected = chi2_contingency(
    observed_matrix
)

print("Chi-Square Statistic:", chi_square_value)

print("P-value:", p_value)

print("Degrees of Freedom:", dof)

print("Expected Frequencies:")
print(expected)


"""12. Interpret the Result"""

if p_value <= alpha:
    print("Reject H0")
    print("There is a significant association.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of an association.")


"""13. Important Statistical Notes

1. Chi-Square Test is used for categorical data.

2. It compares observed and expected frequencies.

3. The test is commonly used for testing independence
   between categorical variables.

4. Expected frequencies should generally be sufficiently
   large for the Chi-Square approximation to be reliable.

5. Observations should be independent.

6. A significant result indicates an association.
   It does not prove causation.

7. For a 2 x 2 table, SciPy applies Yates' continuity
   correction by default.

8. To calculate the uncorrected statistic, use:

   chi2_contingency(
       observed_matrix,
       correction=False
   )
"""
