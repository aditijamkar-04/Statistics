
"""
Statistics Practice
Source notebook: 15. Chi square Test, Annova Test.ipynb

Topic: ANOVA using SciPy and Iris Dataset
Date: 23rd November 2026
"""


"""1. One-Way ANOVA Using SciPy

SciPy provides the f_oneway() function to perform
One-Way ANOVA.

Syntax:

f_oneway(group1, group2, group3, ...)

Returns:

1. F-statistic
2. P-value

F-statistic:
Measures the ratio of between-group variation
to within-group variation.

P-value:
Measures how strongly the observed data conflicts
with the null hypothesis.
"""


"""2. Perform ANOVA on Three Groups"""

from scipy.stats import f_oneway

g1 = [10, 12, 14, 16, 18]

g2 = [20, 22, 24, 26, 28]

g3 = [15, 17, 19, 21, 23]


"""3. Calculate F-statistic and P-value"""

f_stat, p_value = f_oneway(
    g1,
    g2,
    g3
)

print("F-statistic:", f_stat)

print("P-value:", p_value)


"""4. Statistical Decision

Significance Level = 0.05

If P-value <= 0.05:

Reject H0.

There is evidence that at least one group mean
is different.

If P-value > 0.05:

Fail to reject H0.

There is insufficient evidence that group means differ.
"""


sig_level = 0.05

if p_value > sig_level:

    print("Fail to reject H0")

    print("Insufficient evidence that group means differ.")

else:

    print("Reject H0")

    print("At least one group has a different mean.")


"""5. Access Individual Results"""

print("P-value:", p_value)

print("F-statistic:", f_stat)


"""6. ANOVA on Iris Dataset

Dataset: iris.csv

The Iris dataset contains three species:

1. Setosa
2. Versicolor
3. Virginica

We will compare the sepal_length means
of these three species.

H0:

All three species have the same population
mean sepal length.

H1:

At least one species has a different
population mean sepal length.
"""


import pandas as pd

import numpy as np

df = pd.read_csv("Datasets/iris.csv")

print(df.head())


"""7. Inspect Dataset"""

print(df.columns)

print(df["species"].unique())


"""8. Extract Sepal Length for Each Species"""

setosa_sl_group = df[
    df["species"] == "setosa"
]["sepal_length"]

versicolor_sl_group = df[
    df["species"] == "versicolor"
]["sepal_length"]

virginica_sl_group = df[
    df["species"] == "virginica"
]["sepal_length"]


"""9. Perform One-Way ANOVA on Iris Dataset"""

f_stat, p_value = f_oneway(
    setosa_sl_group,
    versicolor_sl_group,
    virginica_sl_group
)

print("F-statistic:", f_stat)

print("P-value:", p_value)


"""10. Statistical Decision"""

sig_level = 0.05

if p_value > sig_level:

    print("Fail to reject H0")

    print("Insufficient evidence that species have different mean sepal lengths.")

else:

    print("Reject H0")

    print("The mean sepal lengths are not all equal.")


"""11. Convert Setosa Sepal Length into a List"""

setosa_sl_lst = list(
    df[
        df["species"] == "setosa"
    ]["sepal_length"]
)


"""12. Create Groups Dictionary"""

Groups = {

    "Setosa": list(
        df[
            df["species"] == "setosa"
        ]["sepal_length"]
    ),

    "Versicolor": list(
        df[
            df["species"] == "versicolor"
        ]["sepal_length"]
    ),

    "Virginica": list(
        df[
            df["species"] == "virginica"
        ]["sepal_length"]
    )

}


"""13. Perform Manual One-Way ANOVA"""

def one_way_Annova(Groups, sig_level):

    Group_mean = {}

    Group_length = {}

    for group_name, data in Groups.items():

        Group_length[group_name] = len(data)

        Group_mean[group_name] = np.mean(data)

    print("Group Means:", Group_mean)

    print("Group Lengths:", Group_length)


    """Calculate Overall Mean"""

    all_values = []

    for group_name in Groups:

        all_values.extend(Groups[group_name])

    overall_mean = np.mean(all_values)

    print("Overall Mean:", overall_mean)


    """Calculate Between-Group Sum of Squares"""

    SSB = 0

    for group_name in Groups:

        n = Group_length[group_name]

        SSB += (
            n * (Group_mean[group_name] - overall_mean) ** 2
        )

    print("Sum of Squares Between:", SSB)


    """Calculate Within-Group Sum of Squares"""

    SSW = 0

    for group_name in Groups:

        for value in Groups[group_name]:

            SSW += (
                value - Group_mean[group_name]
            ) ** 2

    print("Sum of Squares Within:", SSW)


    """Calculate Degrees of Freedom"""

    k = len(Groups)

    N = len(all_values)

    dof_between = k - 1

    dof_within = N - k

    print("DOF Between:", dof_between)

    print("DOF Within:", dof_within)


    """Calculate Mean Squares"""

    MSB = SSB / dof_between

    MSW = SSW / dof_within

    print("MSB:", MSB)

    print("MSW:", MSW)


    """Calculate F-statistic"""

    F_statistics = MSB / MSW

    print("F-statistic:", F_statistics)


    """Calculate Critical Value"""

    from scipy.stats import f

    F_critical_value = f.ppf(
        1 - sig_level,
        dof_between,
        dof_within
    )

    print("Critical Value:", F_critical_value)


    """Statistical Decision"""

    if F_statistics > F_critical_value:

        print("Reject H0")

        print("At least one group has a different mean.")

    else:

        print("Fail to reject H0")

        print("Insufficient evidence that group means differ.")

    return F_statistics, F_critical_value


"""14. Apply Manual ANOVA on Iris Dataset"""

sig_level = 0.05

result = one_way_Annova(
    Groups,
    sig_level
)


"""15. Important Points

1. f_oneway() performs One-Way ANOVA using SciPy.

2. F-statistic is calculated using the ratio
   of between-group variance to within-group variance.

3. P-value helps us make a statistical decision.

4. A small p-value (<= 0.05) provides evidence
   against the null hypothesis.

5. ANOVA does not identify which particular
   groups are different.

6. Post-hoc tests such as Tukey's HSD can be used
   to identify pairwise group differences.

7. The same ANOVA test can be implemented manually
   using SSB, SSW, MSB, MSW and F-statistic.
"""
