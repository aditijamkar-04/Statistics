
"""
Statistics Practice
Topic: Hypothesis Testing
Source notebook: 18. Hypothesis Testing
Date: 30th November 2026

HYPOTHESIS TESTING

Hypothesis testing is a statistical method used to make
decisions about a population using sample data.

Need for Hypothesis Testing:

It helps us determine whether an observed difference or
relationship is statistically significant or may have
occurred due to random variation.

PROCESS OF HYPOTHESIS TESTING

1. Define the hypothesis.
2. Calculate the test statistic.
3. Calculate the p-value.
4. Compare the p-value with the significance level.
5. Make a statistical decision.

HYPOTHESES

H0 (Null Hypothesis):
There is no significant difference or relationship.

H1 (Alternative Hypothesis):
There is a significant difference or relationship.

SIGNIFICANCE LEVEL (ALPHA)

Alpha is the probability threshold used to make a decision.

Common significance level:
- 0.05 (5%)
- 0.01 (1%)
- 0.10 (10%)

P-VALUE

The p-value measures how compatible the observed data
is with the null hypothesis, assuming H0 is true.

Decision:

If p_value <= alpha:
    Reject H0.

If p_value > alpha:
    Fail to reject H0.

IMPORTANT:
A p-value is not the probability that H0 is true.
Statistical significance does not always mean practical
or business significance.


HYPOTHESIS TESTING CHART

1. CHECK WHETHER A SAMPLE MEAN DIFFERS FROM A CONSTANT

   One-sample tests:

   a. One-sample Z-test:
      Population standard deviation is known.

   b. One-sample T-test:
      Population standard deviation is unknown.

   c. Permutation test:
      A non-parametric approach that can be used when
      suitable assumptions for parametric tests are
      not appropriate.

2. CHECK WHETHER TWO INDEPENDENT GROUP MEANS DIFFER

   a. Two-sample Z-test:
      Population standard deviations are known.

   b. Two-sample T-test:
      Population standard deviations are unknown.

   c. Permutation test:
      Can compare group differences without relying
      on a specific parametric distribution.

3. CHECK WHETHER MORE THAN TWO GROUP MEANS DIFFER

   One-way ANOVA.

4. CHECK WHETHER DATA FOLLOWS A PARTICULAR DISTRIBUTION

   a. One-sample KS test.
   b. Anderson-Darling test.

5. CHECK WHETHER TWO SAMPLES FOLLOW THE SAME DISTRIBUTION

   Two-sample KS test.

   Note:
   The standard Anderson-Darling test is commonly used
   for goodness-of-fit testing. Two-sample variants also
   exist, but they require a suitable implementation.

6. CHECK RELATIONSHIP BETWEEN TWO CATEGORICAL VARIABLES

   Chi-square test of independence.

7. CHECK WHETHER A NUMERICAL VARIABLE DIFFERS ACROSS
   CATEGORIES

   One-way ANOVA, when its assumptions are appropriate.

IMPORTANT ASSUMPTIONS

Z-test:
- Independent observations.
- Population standard deviation is known.
- Sampling distribution of the mean is approximately normal.

T-test:
- Independent observations, depending on the test design.
- Population standard deviation is unknown.
- Normality is especially important for small samples.

Chi-square test:
- Categorical frequency data.
- Independent observations.
- Expected cell frequencies should be sufficiently large.

One-way ANOVA:
- Independent observations.
- Approximately normal residuals within groups.
- Equal population variances for classical one-way ANOVA.

KS test:
- Independent observations.
- The reference distribution and parameter estimation
  must be handled correctly.

Anderson-Darling test:
- Independent observations.
- Critical values must match the tested distribution
  and parameter-estimation procedure.
"""


"""
PYTHON LIBRARIES

NumPy:
Used for numerical calculations and random sampling.

Pandas:
Used for reading, cleaning and analyzing datasets.

SciPy:
Provides statistical tests such as:
- chi2_contingency()
- f_oneway()
- kstest()
- anderson()
"""

import numpy as np
import pandas as pd


"""
DATASET LOADING

Dataset:
statistical_tests_practice_1000.csv

Relative path:
Datasets/statistical_tests_practice_1000.csv
"""

df = pd.read_csv("Datasets/statistical_tests_practice_1000.csv")

print(df.head())

print("\nDataset columns:")

print(df.columns)

print("\nDataset information:")

print(df.info())
