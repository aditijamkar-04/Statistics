
"""
Statistics Practice
Source notebook: 13. Emperical Bootstrapinng,Hypothesis.ipynb

Topic: Hypothesis Testing and Permutation Test
Date: 16th November 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


"""1. Hypothesis Testing

Hypothesis Testing is a statistical method used
to make decisions about a population using sample data.

It helps us determine whether an observed difference
or relationship is statistically significant.

Example:

X = Heights of students in Class 1
Y = Heights of students in Class 2

We want to check whether the average heights
of the two classes are different.

Let:

mu1 = Average height of Class 1
mu2 = Average height of Class 2

Test Statistic:

mu1 - mu2

If mu1 - mu2 = 0:
There is no difference between the population means.

If mu1 - mu2 != 0:
There is a difference between the population means.
"""


"""2. Examples of Hypothesis Testing

Example 1:

A person has a fever and takes a Vitamin C tablet.
The fever later recovers.

We cannot conclude that Vitamin C caused the recovery
just because the two events occurred together.

Example 2:

One person makes an observation about people in a city.
We cannot generalize that observation to an entire state
without sufficient evidence.

Hypothesis testing helps us evaluate claims using data.
"""


"""3. Steps in Hypothesis Testing

Step 1: Define the test statistic.

Step 2: Define the hypotheses.

Step 3: Conduct an experiment and calculate the test statistic.

Step 4: Calculate the p-value.

Step 5: Compare the p-value with the significance level.

Step 6: Make a statistical decision.
"""


"""4. Null and Alternative Hypothesis

H0 = Null Hypothesis

There is no difference between the average heights
of students in Class 1 and Class 2.

H1 = Alternative Hypothesis

There is a difference between the average heights
of students in Class 1 and Class 2.

Mathematically:

H0: mu1 - mu2 = 0

H1: mu1 - mu2 != 0

This is a two-tailed hypothesis test.
"""


"""5. P-value

P-value is the probability of observing a test statistic
as extreme as, or more extreme than, the observed result,
assuming the null hypothesis is true.

P-value = P(Observed or more extreme result | H0 is true)

A smaller p-value provides stronger evidence
against the null hypothesis.

Important:
P-value is NOT the probability that H0 is true.
"""


"""6. Significance Level

Significance level is represented by alpha.

Common significance levels:

1%
5%
10%
15%

The significance level depends on the criticality
of the problem.

Decision rule:

If p-value <= alpha:
Reject H0.

If p-value > alpha:
Fail to reject H0.

We should not say that H0 is proven or accepted.
We only determine whether there is sufficient evidence
to reject it.
"""


"""7. Example: Comparing Two Classes

Suppose we have two groups of student heights.

Class 1:
174, 158, 158

Class 2:
168, 192, 160

We want to test whether their population means differ.

H0: mu1 - mu2 = 0

H1: mu1 - mu2 != 0
"""


"""8. Hypothesis Testing - Real-World Example

Suppose a company introduces a new Netflix interface.

Old interface:
Average time spent = 30 minutes

New interface:
Average time spent = 40 minutes

We want to determine whether the new interface
significantly changes the average time spent.

H0: No change in average time spent.

H1: There is a change in average time spent.

We need sample data and an appropriate statistical test
to make this decision.
"""


"""9. Coin Toss Hypothesis Testing

Task:

Check whether a coin is biased towards heads.

H0: The coin is unbiased.

P(Head) = 0.5

H1: The coin is biased towards heads.

P(Head) > 0.5

Experiment:

Toss the coin five times.

Observed result:

H H H H H

Test Statistic:

X = Number of heads

Observed X = 5

Under H0, the probability of getting five heads is:

P(X = 5) = (0.5)^5 = 1/32

This is a one-sided test because the alternative
hypothesis specifically checks for bias towards heads.
"""


"""10. Calculate Coin Toss Probability"""

from scipy.stats import binomtest

number_of_heads = 5

number_of_tosses = 5

probability_of_head = 0.5

result = binomtest(
    number_of_heads,
    number_of_tosses,
    probability_of_head,
    alternative="greater"
)

print("P-value:", result.pvalue)

alpha = 0.05

if result.pvalue <= alpha:
    print("Reject H0")
    print("There is evidence that the coin is biased towards heads.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of bias towards heads.")


"""11. Different Types of Hypothesis Tests

1. Permutation Test
2. Kolmogorov-Smirnov Test
3. Anderson-Darling Test
4. T-test
5. Z-test
6. ANOVA Test
7. Chi-Square Test
"""


"""12. Permutation Test

Permutation Test is a non-parametric statistical test.

It is useful when we want to compare differences
between two groups.

It can be useful for small samples,
provided the observations are exchangeable
under the null hypothesis.

Steps:

1. Calculate the original difference between two groups.

2. Combine both samples.

3. Randomly shuffle the combined observations.

4. Divide the shuffled data into two groups
   of their original sizes.

5. Calculate the difference between the group means.

6. Repeat the process many times.

7. Compare the simulated differences with
   the original observed difference.

The proportion of equally extreme or more extreme
permuted differences estimates the p-value.
"""


"""13. Permutation Test Function"""

def permutation_test(
    sample1,
    sample2,
    no_of_permutation,
    sig_level
):

    sample1 = np.asarray(sample1)

    sample2 = np.asarray(sample2)

    original_diff = abs(
        np.mean(sample1) - np.mean(sample2)
    )

    combined_sample = np.concatenate(
        (sample1, sample2)
    )

    diff_lst = []

    for i in range(no_of_permutation):

        shuffled_data = np.random.permutation(
            combined_sample
        )

        new_sample1 = shuffled_data[:len(sample1)]

        new_sample2 = shuffled_data[len(sample1):]

        new_diff = abs(
            np.mean(new_sample1) - np.mean(new_sample2)
        )

        diff_lst.append(new_diff)

    diff_arr = np.array(diff_lst)

    count = np.sum(diff_arr >= original_diff)

    p_value = (count + 1) / (no_of_permutation + 1)

    print("Original Difference:", original_diff)

    print("P-value:", p_value)

    if p_value <= sig_level:
        print("Reject H0")
        print("There is evidence of a difference.")
    else:
        print("Fail to reject H0")
        print("There is insufficient evidence of a difference.")

    return p_value


"""14. Perform Permutation Test"""

sample1 = np.random.randint(150, 190, 50)

sample2 = np.random.randint(150, 190, 50)

no_of_permutation = 1000

sig_level = 0.05

permutation_test(
    sample1,
    sample2,
    no_of_permutation,
    sig_level
)


"""15. NumPy Boolean Condition Example"""

a1 = np.array([2, 3, 4, 5, 6, 7])

np.sum(a1 > 5)
