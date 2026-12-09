
"""
Statistics Practice
Topic: Z-Test, Chi-Square Test and One-Way ANOVA
Source notebook: 18. Hypothesis Testing

PART 1: ONE-SAMPLE Z-TEST

A one-sample Z-test determines whether a sample mean
is significantly different from a hypothesized
population mean.

When do we use it?
- Population standard deviation is known.
- Observations are independent.
- The sampling distribution of the mean is approximately normal.

Hypothesis:

H0: Sample population mean equals the hypothesized mean.
H1: Sample population mean differs from the hypothesized mean.

Formula:

SE = population_sd / sqrt(n)

Z = (sample_mean - population_mean) / SE

For a two-tailed test:
- If p_value <= alpha, reject H0.
- Otherwise, fail to reject H0.


PART 2: CHI-SQUARE TEST OF INDEPENDENCE

The Chi-square test of independence checks whether
two categorical variables have a significant relationship.

Example:
Gender and Purchase.

H0: Gender and purchase are independent.
H1: Gender and purchase are associated.

Expected frequency:

Expected = (Row Total * Column Total) / Grand Total

Test statistic:

Chi-square = sum((Observed - Expected)**2 / Expected)

Degrees of freedom:

df = (number_of_rows - 1) * (number_of_columns - 1)


PART 3: ONE-WAY ANOVA

One-way ANOVA checks whether the means of three or more
independent groups are significantly different.

Example:
Monthly sales across departments:
- Sales
- HR
- IT

H0: All group population means are equal.
H1: At least one group mean is different.

Decision:
If p_value <= alpha, reject H0.

Note:
ANOVA identifies whether at least one group mean differs.
It does not directly identify which groups differ.
A suitable post-hoc test is needed for that.
"""

import numpy as np
import pandas as pd

from scipy.stats import norm
from scipy.stats import chi2_contingency
from scipy.stats import f_oneway


"""
DATASET LOADING
"""

df = pd.read_csv("Datasets/statistical_tests_practice_1000.csv")

print(df.head())

print("\nDataset columns:")

print(df.columns)


"""
PART 1: ONE-SAMPLE Z-TEST

Question:
Is the average monthly sales significantly different
from 5000?
"""


def one_Sample_ztest(sample, population_mean, population_sd, sig_level=0.05):

    n = len(sample)

    if n == 0:
        raise ValueError("Sample cannot be empty.")

    if population_sd <= 0:
        raise ValueError("Population SD must be positive.")

    sample_mean = np.mean(sample)

    SE = population_sd / np.sqrt(n)

    z_Stats = (sample_mean - population_mean) / SE

    # Two-tailed p-value.
    p_value = 2 * norm.sf(abs(z_Stats))

    # Two-tailed critical value.
    critical_value = norm.ppf(1 - sig_level / 2)

    print("\nOne-Sample Z-Test")

    print("Sample mean:", sample_mean)

    print("Population mean:", population_mean)

    print("Standard Error:", SE)

    print("Z Statistic:", z_Stats)

    print("Critical Value:", critical_value)

    print("P-value:", p_value)

    if p_value <= sig_level:

        print("H0 is rejected.")

        print(
            "There is a significant difference between "
            "sample mean and population mean."
        )

    else:

        print("Fail to reject H0.")

        print(
            "There is insufficient evidence of a significant "
            "difference between sample mean and population mean."
        )


population = df["monthly_sales"]

sample = np.random.choice(
    population,
    size=40,
    replace=True
)

population_mean = 5000

# Original notebook uses the standard deviation of the
# complete monthly_sales column as the population SD.
population_sd = np.std(population, ddof=0)

sig_level = 0.05

one_Sample_ztest(
    sample,
    population_mean,
    population_sd,
    sig_level
)


"""
PART 2: CHI-SQUARE TEST OF INDEPENDENCE

Question:
Is gender related to purchase?

We use a contingency table to calculate observed frequencies.
"""


print("\nUnique Gender Values:")

print(df["gender"].unique())


print("\nUnique Purchase Values:")

print(df["purchased"].unique())


observed = pd.crosstab(
    df["gender"],
    df["purchased"]
)

print("\nObserved Frequency Table:")

print(observed)


chi2_stat, p_value, dof, expected = chi2_contingency(observed)

print("\nChi-Square Test")

print("Chi-Square Statistic:", chi2_stat)

print("P-value:", p_value)

print("Degrees of Freedom:", dof)

print("Expected Frequencies:")

print(expected)


if p_value <= sig_level:

    print("H0 is rejected.")

    print("Gender and purchase are significantly associated.")

else:

    print("Fail to reject H0.")

    print("Insufficient evidence of an association between gender and purchase.")


"""
PART 3: ONE-WAY ANOVA

Question:
Does average monthly sales differ across departments?

Groups:
- Sales
- HR
- IT
"""


print("\nAvailable Departments:")

print(df["department"].unique())


sales = df[
    df["department"] == "Sales"
]["monthly_sales"].dropna()


HR = df[
    df["department"] == "HR"
]["monthly_sales"].dropna()


IT = df[
    df["department"] == "IT"
]["monthly_sales"].dropna()


print("\nSales Department Mean:", np.mean(sales))

print("HR Department Mean:", np.mean(HR))

print("IT Department Mean:", np.mean(IT))


if min(len(sales), len(HR), len(IT)) < 2:

    raise ValueError(
        "Each department must contain at least two observations."
    )


F_statistic, p_value = f_oneway(
    sales,
    HR,
    IT
)


print("\nOne-Way ANOVA")

print("F Statistic:", F_statistic)

print("P-value:", p_value)


if p_value <= sig_level:

    print("H0 is rejected.")

    print(
        "At least one department has a significantly different "
        "average monthly sales."
    )

else:

    print("Fail to reject H0.")

    print(
        "Insufficient evidence that average monthly sales "
        "differ across departments."
    )
