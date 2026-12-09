
"""
Statistics Practice
Source notebook: 15. Chi square Test, Annova Test.ipynb

Topic: One-Way ANOVA - Manual Implementation
Date: 23rd November 2026
"""


"""1. ANOVA Test

ANOVA stands for Analysis of Variance.

ANOVA is used to compare the means of three or more
independent groups.

Requirements:

1. One numerical column.
2. One categorical column.

Types of ANOVA:

1. One-Way ANOVA
2. Two-Way ANOVA

One-Way ANOVA is used when we have one categorical
independent variable and one numerical dependent variable.

Example:

Group1    Group2    Group3

20        30        40
15        25        40
45        35        45
"""


"""2. Hypothesis

H0 (Null Hypothesis):

All groups are having the same population mean.

H1 (Alternative Hypothesis):

At least one group has a different population mean.
"""


"""3. Steps in One-Way ANOVA

Step 1: Calculate the mean of each group.

Step 2: Calculate the overall mean of all observations.

Step 3: Calculate Between-Group Sum of Squares (SSB).

SSB = Sum of ni * (Group Mean - Overall Mean)^2

Step 4: Calculate Within-Group Sum of Squares (SSW).

SSW = Sum of (Individual Value - Group Mean)^2

Step 5: Calculate Degrees of Freedom.

DF Between = Number of Groups - 1

DF Within = Total Number of Observations - Number of Groups

Step 6: Calculate Mean Squares.

MSB = SSB / DF Between

MSW = SSW / DF Within

Step 7: Calculate F-statistic.

F-statistic = MSB / MSW

Step 8: Compare F-statistic with the critical value.
"""


def one_way_Annova(Groups, sig_level):

    if len(Groups) < 2:
        raise ValueError("At least two groups are required.")

    if not 0 < sig_level < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    for group_name, data in Groups.items():

        if len(data) == 0:
            raise ValueError(f"{group_name} cannot be empty.")

        if not np.all(np.isfinite(data)):
            raise ValueError(f"{group_name} contains invalid values.")

    """Step 1: Calculate Mean of Each Group"""

    Group_mean = {}

    Group_length = {}

    for group_name in Groups:

        data = Groups[group_name]

        Group_length[group_name] = len(data)

        total = 0

        for i in data:

            total += i

        mean = total / Group_length[group_name]

        Group_mean[group_name] = mean

    print("Group Means:", Group_mean)

    print("Group Lengths:", Group_length)


    """Step 2: Calculate Overall Mean"""

    total_sum = 0

    total_ele = 0

    for group_name in Groups:

        for values in Groups[group_name]:

            total_sum += values

        total_ele += len(Groups[group_name])

    overall_mean = total_sum / total_ele

    print("Overall Mean:", overall_mean)


    """Step 3: Calculate Between-Group Sum of Squares"""

    SSB = 0

    for group_name in Groups:

        n = Group_length[group_name]

        SSB += (
            n * (Group_mean[group_name] - overall_mean) ** 2
        )

    print("Sum of Squares Between:", SSB)


    """Step 4: Calculate Within-Group Sum of Squares"""

    SSW = 0

    for group_name in Groups:

        for value in Groups[group_name]:

            SSW += (
                value - Group_mean[group_name]
            ) ** 2

    print("Sum of Squares Within:", SSW)


    """Step 5: Calculate Degrees of Freedom"""

    k = len(Groups)

    dof_between = k - 1

    dof_within = total_ele - k

    print("DOF Between:", dof_between)

    print("DOF Within:", dof_within)


    """Step 6: Calculate Mean Squares"""

    MSB = SSB / dof_between

    MSW = SSW / dof_within

    print("Mean Square Between:", MSB)

    print("Mean Square Within:", MSW)


    """Step 7: Calculate F-statistic"""

    if MSW == 0:

        raise ValueError(
            "Within-group variance is zero; F-statistic cannot be calculated normally."
        )

    F_statistics = MSB / MSW

    print("F-statistic:", F_statistics)


    """Step 8: Calculate Critical Value"""

    from scipy.stats import f

    F_critical_value = f.ppf(
        1 - sig_level,
        dof_between,
        dof_within
    )

    print("Critical Value:", F_critical_value)


    """Step 9: Statistical Decision"""

    if F_statistics > F_critical_value:

        print("Reject H0")

        print("At least one group has a different mean.")

    else:

        print("Fail to reject H0")

        print("Insufficient evidence that group means differ.")

    return F_statistics, F_critical_value


"""4. Apply One-Way ANOVA"""

Groups = {

    "Group1": [10, 12, 14, 16, 18],

    "Group2": [20, 22, 24, 26, 28],

    "Group3": [15, 17, 19, 21, 23]

}

sig_level = 0.05

result = one_way_Annova(
    Groups,
    sig_level
)


"""5. Calculate Overall Mean Using NumPy"""

import numpy as np

arr = np.array([
    10, 12, 14, 16, 18,
    20, 22, 24, 26, 28,
    15, 17, 19, 21, 23
])

np.mean(arr)


"""6. Important Points

1. SSB measures variation between group means.

2. SSW measures variation within individual groups.

3. MSB is the average between-group variation.

4. MSW is the average within-group variation.

5. F-statistic is the ratio of MSB to MSW.

6. A large F-statistic provides evidence that
   at least one group mean is different.

7. ANOVA tells us whether a difference exists,
   but does not identify exactly which groups differ.

8. ANOVA assumes independent observations,
   approximately normal residuals within groups,
   and equal population variances.
"""
