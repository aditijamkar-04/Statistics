
# Statistical Tests Comparison – Cheat Sheet

## 1. Why Do We Need Statistical Tests?

Statistical tests help us make decisions using sample data.

They help answer questions such as:

- Is the average salary different from a given value?
- Are two groups significantly different?
- Are two categorical variables associated?
- Does the data follow a normal distribution?
- Are the means of multiple groups different?

---

## 2. Statistical Tests – Quick Comparison

| Test | Purpose | Data / Situation |
|---|---|---|
| One-Sample Z-Test | Compare one sample mean with a reference mean | Numerical |
| Two-Sample Z-Test | Compare two independent means | Numerical |
| One-Sample T-Test | Compare one sample mean with a reference mean | Numerical |
| Independent T-Test | Compare two independent group means | Numerical |
| Welch's T-Test | Compare two independent means with unequal variances allowed | Numerical |
| Paired T-Test | Compare two related measurements | Numerical |
| Permutation Test | Test a difference using random shuffling | Depends on statistic |
| Chi-Square Goodness of Fit | Compare observed and expected frequencies | Categorical |
| Chi-Square Independence | Check association between two categorical variables | Categorical |
| One-Way ANOVA | Compare three or more group means | Numerical + categorical |
| KS One-Sample | Compare sample with a theoretical distribution | Continuous |
| KS Two-Sample | Compare two sample distributions | Continuous |
| Anderson-Darling | Check distributional fit | Depends on distribution |
| Bootstrap | Estimate uncertainty using resampling | Depends on statistic |

---

## 3. Z-Test vs T-Test

| Z-Test | T-Test |
|---|---|
| Population SD is known | Population SD is unknown |
| Uses population SD | Uses sample SD |
| Uses normal distribution | Uses t-distribution |
| Z-statistic | T-statistic |
| Common in known-SD settings | Common in practical sample analysis |

### Z-Test Formula

Z = (X̄ - μ) / (σ / √n)

### T-Test Formula

t = (X̄ - μ) / (s / √n)

Interview point:

The choice is not based only on whether sample size
is greater than or less than 30. Population SD,
sampling conditions and distributional assumptions
also matter.

---

## 4. One-Sample vs Two-Sample vs Paired T-Test

| Test | When to Use | Example |
|---|---|---|
| One-Sample T-Test | One sample vs a reference value | Average salary vs ₹30,000 |
| Independent T-Test | Two unrelated groups | Salary of Sales vs HR employees |
| Paired T-Test | Same subjects measured twice or matched pairs | Before vs after training scores |

Python:

```python
from scipy.stats import (
    ttest_1samp,
    ttest_ind,
    ttest_rel
)

# One-sample
sample = [22, 24, 25, 23, 26]

print(
    ttest_1samp(sample, popmean=20)
)

# Independent samples
group1 = [22, 24, 25, 23, 26]
group2 = [18, 19, 20, 21, 19]

print(
    ttest_ind(
        group1,
        group2,
        equal_var=False
    )
)

# Paired samples
before = [50, 55, 60, 58, 52]
after = [55, 60, 65, 62, 58]

print(
    ttest_rel(before, after)
)
```

---

## 5. T-Test vs ANOVA

| T-Test | ANOVA |
|---|---|
| Usually compares two means | Compares three or more means |
| Uses t-statistic | Uses F-statistic |
| Example: Sales vs HR | Example: Sales vs HR vs IT |

Important:

ANOVA tells us whether at least one group mean differs.
Post-hoc tests are needed to identify which groups differ.

Python:

```python
from scipy.stats import f_oneway

sales = [5000, 5200, 5100, 5300]
hr = [4500, 4600, 4700, 4550]
it = [6000, 6200, 6100, 6300]

result = f_oneway(
    sales,
    hr,
    it
)

print(result)
```

---

## 6. Chi-Square vs ANOVA

| Chi-Square Test | ANOVA |
|---|---|
| Works with categorical frequency data | Compares numerical group means |
| Tests association or goodness of fit | Tests mean differences |
| Uses chi-square statistic | Uses F-statistic |
| Example: Gender vs Purchase | Example: Salary across departments |

Example:

Chi-Square:
- Gender: Male / Female
- Purchase: Yes / No

ANOVA:
- Department: Sales / HR / IT
- Salary: Numerical values

---

## 7. KS Test vs Anderson-Darling Test

| KS Test | Anderson-Darling Test |
|---|---|
| Compares empirical and theoretical CDFs | Tests distributional fit |
| Uses maximum CDF difference | Gives more weight to tail differences |
| Can be one-sample or two-sample | Commonly used for one-sample distribution checking |
| Statistic: D | Statistic: A² |

Important:

When testing normality, ordinary one-sample KS p-values
are not calibrated if the normal mean and SD are estimated
from the same data. Use an appropriate adjusted method
or another normality test.

---

## 8. Bootstrap vs Permutation Test

| Bootstrap | Permutation |
|---|---|
| Estimates uncertainty of a statistic | Tests a hypothesis |
| Samples with replacement | Shuffles observations |
| Builds bootstrap distribution | Builds null distribution |
| Often used for confidence intervals | Often used for p-values |

Memory trick:

Bootstrap = Resample

Permutation = Shuffle

---

## 9. Parametric vs Non-Parametric Tests

### Parametric Tests

These tests use assumptions about the population
distribution or model parameters.

Examples:

- Z-Test
- T-Test
- ANOVA

### Non-Parametric Tests

These methods generally require fewer distributional
assumptions or use ranks/resampling.

Examples:

- Mann-Whitney U Test
- Wilcoxon Signed-Rank Test
- Kruskal-Wallis Test
- Permutation Test

Important:

Non-parametric does not mean assumption-free.
Each test still has its own assumptions.

---

## 10. Test Selection Guide

### Step 1: What is your objective?

| Objective | Suitable Test |
|---|---|
| Compare one mean with a reference value | One-Sample Z / T-Test |
| Compare two independent means | Independent T-Test / Welch's T-Test |
| Compare before and after measurements | Paired T-Test |
| Compare three or more means | ANOVA |
| Check association between categorical variables | Chi-Square Independence |
| Compare observed and expected frequencies | Chi-Square Goodness of Fit |
| Compare a sample with a theoretical distribution | One-Sample KS / AD |
| Compare two continuous distributions | Two-Sample KS |
| Estimate confidence interval through resampling | Bootstrap |
| Test group difference through shuffling | Permutation Test |

### Simple Decision Flow

1. Numerical or categorical data?
2. If categorical frequency data:
   - Goodness of fit → Chi-Square Goodness of Fit.
   - Association between two variables → Chi-Square Independence.
3. If numerical data:
   - One group vs reference → One-Sample Z / T-Test.
   - Two independent groups → Independent T-Test.
   - Related measurements → Paired T-Test.
   - Three or more groups → ANOVA.
4. If distribution checking:
   - One sample vs theoretical distribution → KS / AD.
   - Two samples → Two-Sample KS.

Always check assumptions before selecting the final test.

---

## 11. Important SciPy Functions

| Function | Statistical Test |
|---|---|
| stats.norm.cdf() | Normal CDF |
| stats.norm.ppf() | Normal critical value |
| stats.ttest_1samp() | One-Sample T-Test |
| stats.ttest_ind() | Independent T-Test |
| stats.ttest_rel() | Paired T-Test |
| stats.f_oneway() | One-Way ANOVA |
| stats.chi2_contingency() | Chi-Square Independence |
| stats.chisquare() | Chi-Square Goodness of Fit |
| stats.ks_1samp() | One-Sample KS |
| stats.ks_2samp() | Two-Sample KS |
| stats.anderson() | Anderson-Darling |
| stats.mannwhitneyu() | Mann-Whitney U |
| stats.wilcoxon() | Wilcoxon Signed-Rank |
| stats.kruskal() | Kruskal-Wallis |

---

## 12. Interview Questions

### Q1. How do you select a statistical test?

I first identify the data type, number of groups,
whether the groups are independent or paired,
the objective of the analysis and the test assumptions.

### Q2. When do you use a T-Test?

I use a T-test to compare means when population
standard deviation is unknown.

### Q3. When do you use ANOVA?

I use ANOVA to compare the means of three or more groups.

### Q4. What is the difference between Chi-Square and ANOVA?

Chi-Square is used for categorical frequency data,
whereas ANOVA compares numerical means across groups.

### Q5. What is the difference between Bootstrap and Permutation?

Bootstrap estimates the sampling uncertainty of a statistic
using resampling with replacement. Permutation testing
evaluates a hypothesis by shuffling observations.

### Q6. What is the difference between KS and AD?

Both assess distributional fit. Anderson-Darling gives
more weight to tail differences, while KS uses the
maximum difference between CDFs.

### Q7. Can we use a T-Test for three groups?

A standard pairwise T-test is designed for two groups.
For three or more groups, ANOVA is generally used first.

### Q8. Does a significant ANOVA tell us which groups differ?

No. It tells us that at least one group mean differs.
Post-hoc tests help identify the groups.

---

## 13. Final Interview Revision Table

| Concept | Remember |
|---|---|
| Z-Test | Known population SD |
| T-Test | Unknown population SD |
| Paired T-Test | Related observations |
| Welch's T-Test | Unequal variances allowed |
| ANOVA | Three or more group means |
| Chi-Square | Categorical frequencies |
| KS | CDF comparison |
| AD | Distribution fit; tail-sensitive |
| Bootstrap | Sampling with replacement |
| Permutation | Random shuffling |
| P-Value | Evidence against H0 |
| Alpha | Significance threshold |
| Type I Error | Reject true H0 |
| Type II Error | Fail to reject false H0 |

---

## Quick Memory Tricks

- Z = Known population SD.
- T = Sample SD.
- Paired = Same subjects twice.
- ANOVA = Multiple group means.
- Chi-Square = Categories.
- KS = CDF difference.
- AD = Tail-sensitive distribution test.
- Bootstrap = Replacement.
- Permutation = Shuffling.
- P-value <= Alpha = Reject H0.
