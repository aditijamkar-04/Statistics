
# Hypothesis Testing – Cheat Sheet

## 1. What is Hypothesis Testing?

Hypothesis testing is a statistical method used to make
decisions about a population using sample data.

It helps us determine whether there is enough statistical
evidence to support a particular claim.

Example:

A company claims that the average delivery time is
30 minutes. We collect sample data to test this claim.

---

## 2. Types of Hypotheses

### Null Hypothesis (H0)

The null hypothesis represents the default assumption.
It generally states that there is no significant effect,
difference or relationship.

Example:

H0: μ = 30

### Alternative Hypothesis (H1 or Ha)

The alternative hypothesis represents the claim that
we want to investigate.

Example:

H1: μ != 30

---

## 3. Types of Hypothesis Tests

### Two-Tailed Test

Used when we want to check whether a value is
different in either direction.

H0: μ = μ0

H1: μ != μ0

### Right-Tailed Test

Used when we want to check whether a value is greater.

H0: μ <= μ0

H1: μ > μ0

### Left-Tailed Test

Used when we want to check whether a value is smaller.

H0: μ >= μ0

H1: μ < μ0

---

## 4. Significance Level (Alpha)

Significance level is the probability of rejecting
a true null hypothesis.

Common values:

- 0.10 = 10%
- 0.05 = 5%
- 0.01 = 1%

Usually:

alpha = 0.05

A smaller alpha means stronger evidence is required
to reject the null hypothesis.

---

## 5. P-Value

P-value is the probability, assuming the null hypothesis
is true, of observing a result at least as extreme
as the result obtained.

Decision:

- If p-value <= alpha:
  Reject H0.

- If p-value > alpha:
  Fail to reject H0.

Important:

Fail to reject H0 does not mean that H0 is proven true.

---

## 6. Type I and Type II Errors

| Error | Meaning |
|---|---|
| Type I Error | Rejecting a true H0 |
| Type II Error | Failing to reject a false H0 |

Type I Error:

Probability = alpha

Type II Error:

Probability = beta

Statistical Power:

Power = 1 - beta

---

## 7. Z-Test

A Z-test is used to test population mean hypotheses
when population standard deviation is known and
the sampling distribution conditions are satisfied.

### One-Sample Z-Test

Used to compare one sample mean with a known
or hypothesized population mean.

Formula:

Z = (X̄ - μ) / (σ / √n)

Where:

- X̄ = Sample mean
- μ = Hypothesized population mean
- σ = Population standard deviation
- n = Sample size

Python:

```python
from scipy.stats import norm
import numpy as np

sample = [52, 55, 51, 54, 53]

population_mean = 50
population_std = 5

z_score = (
    np.mean(sample) - population_mean
) / (
    population_std / np.sqrt(len(sample))
)

p_value = 2 * norm.sf(abs(z_score))

print("Z-score:", z_score)
print("P-value:", p_value)
```

### Two-Sample Z-Test

Used to compare two independent population means
when both population standard deviations are known.

Formula:

Z = (X̄1 - X̄2) /
    √(σ1²/n1 + σ2²/n2)

---

## 8. T-Test

A T-test is used to test population mean hypotheses
when population standard deviation is unknown.

It uses sample standard deviation.

### One-Sample T-Test

Used to compare one sample mean with a hypothesized
population mean.

Formula:

t = (X̄ - μ) / (s / √n)

Python:

```python
from scipy.stats import ttest_1samp

sample = [52, 55, 51, 54, 53]

t_stat, p_value = ttest_1samp(
    sample,
    popmean=50
)

print("T-statistic:", t_stat)
print("P-value:", p_value)
```

### Two-Sample T-Test

Used to compare the means of two independent groups.

Welch's T-test does not assume equal population
variances.

Python:

```python
from scipy.stats import ttest_ind

group1 = [52, 55, 51, 54, 53]
group2 = [48, 49, 50, 47, 51]

t_stat, p_value = ttest_ind(
    group1,
    group2,
    equal_var=False
)

print("T-statistic:", t_stat)
print("P-value:", p_value)
```

---

## 9. Permutation Test

A permutation test is a non-parametric method used
to test whether the observed difference between
groups could reasonably occur under the null hypothesis.

Basic steps:

1. Calculate the observed difference.
2. Combine the two groups.
3. Randomly shuffle the combined observations.
4. Split them into groups of their original sizes.
5. Calculate the difference for each permutation.
6. Compare the permutation results with the observed
   difference.

It does not require the same normality assumptions
as a traditional parametric test.

---

## 10. Bootstrap Method

Bootstrapping is a resampling technique used to estimate
the sampling distribution of a statistic.

Steps:

1. Take a sample from the original dataset.
2. Randomly select observations with replacement.
3. Calculate the required statistic.
4. Repeat many times.
5. Use the bootstrap distribution to estimate
   confidence intervals or uncertainty.

Example:

```python
import numpy as np

data = np.array([10, 20, 30, 40, 50])

bootstrap_medians = []

for i in range(1000):

    sample = np.random.choice(
        data,
        size=len(data),
        replace=True
    )

    bootstrap_medians.append(
        np.median(sample)
    )

lower = np.percentile(bootstrap_medians, 2.5)
upper = np.percentile(bootstrap_medians, 97.5)

print("95% CI:", lower, upper)
```

---

## 11. Chi-Square Test

Chi-square tests are used with categorical data.

### Chi-Square Goodness of Fit

Checks whether observed frequencies fit an expected
distribution.

### Chi-Square Test of Independence

Checks whether two categorical variables are associated.

Example:

Gender vs Purchase Status

H0: Gender and purchase status are independent.

H1: Gender and purchase status are associated.

Formula:

χ² = Σ [(Observed - Expected)² / Expected]

Expected Frequency:

E = (Row Total * Column Total) / Grand Total

Degrees of Freedom:

df = (Rows - 1) * (Columns - 1)

Python:

```python
from scipy.stats import chi2_contingency
import pandas as pd

observed = pd.DataFrame(
    [
        [30, 20],
        [15, 35]
    ],
    index=["Male", "Female"],
    columns=["Purchased", "Not Purchased"]
)

chi2, p_value, df, expected = chi2_contingency(
    observed
)

print("Chi-square:", chi2)
print("P-value:", p_value)
print("Degrees of Freedom:", df)
print("Expected Frequencies:")
print(expected)
```

Important:

Chi-square tests require suitable expected cell
frequencies. For very small expected counts, consider
an exact test such as Fisher's exact test for a 2x2 table.

---

## 12. ANOVA Test

ANOVA stands for Analysis of Variance.

It is used to compare the means of three or more groups.

### One-Way ANOVA

Used when we have:

- One categorical independent variable.
- One numerical dependent variable.

Example:

Compare average salary across Sales, HR and IT
departments.

Hypotheses:

H0: All group means are equal.

H1: At least one group mean is different.

F-statistic:

F = Mean Square Between / Mean Square Within

Python:

```python
from scipy.stats import f_oneway

sales = [5000, 5200, 5100, 5300]
hr = [4500, 4600, 4700, 4550]
it = [6000, 6200, 6100, 6300]

f_stat, p_value = f_oneway(
    sales,
    hr,
    it
)

print("F-statistic:", f_stat)
print("P-value:", p_value)
```

Important:

A significant ANOVA result tells us that at least
one group mean differs. It does not tell us exactly
which groups differ. Post-hoc testing can identify
those differences.

---

## 13. Kolmogorov-Smirnov (KS) Test

KS test is used to compare probability distributions.

### One-Sample KS Test

Checks whether sample data follows a specified
theoretical distribution.

Example:

Does the data follow a standard normal distribution?

Python:

```python
from scipy.stats import kstest
import numpy as np

data = np.random.normal(
    loc=0,
    scale=1,
    size=100
)

statistic, p_value = kstest(
    data,
    "norm"
)

print("KS Statistic:", statistic)
print("P-value:", p_value)
```

### Two-Sample KS Test

Checks whether two independent samples come
from the same continuous distribution.

Python:

```python
from scipy.stats import ks_2samp

group1 = [10, 12, 14, 16, 18]
group2 = [11, 13, 15, 17, 19]

statistic, p_value = ks_2samp(
    group1,
    group2
)

print("KS Statistic:", statistic)
print("P-value:", p_value)
```

---

## 14. Anderson-Darling (AD) Test

Anderson-Darling test is used to check whether
sample data follows a specified distribution.

It gives more weight to differences in the tails
than the standard KS statistic.

Python:

```python
from scipy.stats import anderson
import numpy as np

data = np.random.normal(
    loc=0,
    scale=1,
    size=100
)

result = anderson(
    data,
    dist="norm"
)

print("Statistic:", result.statistic)
print("Critical Values:", result.critical_values)
print("Significance Levels:", result.significance_level)
```

Decision at 5% significance level:

- If statistic > critical value:
  Reject H0.

- If statistic <= critical value:
  Fail to reject H0.

---

## 15. Confidence Interval

A confidence interval provides a range of plausible
values for an unknown population parameter.

### Z Confidence Interval

Used when population standard deviation is known
and the relevant normal approximation conditions hold.

CI = X̄ ± Z * (σ / √n)

### T Confidence Interval

Used when population standard deviation is unknown.

CI = X̄ ± t * (s / √n)

Important:

A 95% confidence level means that if we repeatedly
sample and construct intervals using the same method,
approximately 95% of those intervals will contain
the true population parameter.

---

## 16. Important Assumptions

| Test | Important Assumptions |
|---|---|
| Z-Test | Known population SD; suitable sampling conditions |
| T-Test | Independent observations; normality for small samples |
| Welch's T-Test | Independent groups; no equal variance assumption |
| Chi-Square | Independent observations; suitable expected counts |
| ANOVA | Independent observations, approximate normality within groups, equal variances |
| KS Test | Independent observations; continuous distribution |
| AD Test | Depends on the specified distribution and test implementation |
| Permutation Test | Exchangeability under the null hypothesis |

---

## 17. Common Mistakes

1. Confusing p-value with significance level.
2. Saying that failing to reject H0 proves H0 is true.
3. Using a Z-test when population SD is unknown without
   considering a T-test.
4. Applying a chi-square test directly to numerical
   measurements without categorization or another suitable method.
5. Assuming ANOVA identifies exactly which groups differ.
6. Ignoring assumptions of statistical tests.
7. Confusing correlation with causation.
8. Treating a statistically significant result as
   automatically practically important.

---

## 18. Interview Questions

### Q1. What is hypothesis testing?

It is a statistical method used to evaluate a claim
about a population using sample data.

### Q2. What is the difference between H0 and H1?

H0 represents the default assumption, while H1 represents
the alternative claim we want to investigate.

### Q3. What is a p-value?

It is the probability of observing a result at least
as extreme as the observed result, assuming H0 is true.

### Q4. What is the difference between Type I and Type II errors?

Type I means rejecting a true null hypothesis.
Type II means failing to reject a false null hypothesis.

### Q5. Difference between Z-test and T-test?

Z-test generally uses known population standard deviation.
T-test uses sample standard deviation when population
standard deviation is unknown.

### Q6. Why do we use ANOVA?

ANOVA compares the means of three or more groups.

### Q7. What is a Chi-Square Test?

It is used to test goodness of fit or association
between categorical variables.

### Q8. What is a permutation test?

It is a non-parametric resampling method that evaluates
a hypothesis by repeatedly shuffling observations
under the null hypothesis.

### Q9. What is bootstrapping?

It is a resampling method that samples observations
with replacement to estimate uncertainty.

### Q10. What is the difference between KS and AD tests?

Both can assess distributional fit. AD gives more
weight to tail differences, while KS uses the maximum
difference between empirical and theoretical CDFs.

---

## Quick Revision

- H0 = Null Hypothesis
- H1 = Alternative Hypothesis
- Alpha = Significance Level
- P-value <= Alpha = Reject H0
- Type I = Reject true H0
- Type II = Fail to reject false H0
- Z-Test = Population SD known
- T-Test = Population SD unknown
- Permutation = Shuffle and compare
- Bootstrap = Resample with replacement
- Chi-Square = Categorical data
- ANOVA = Compare group means
- KS = Compare distributions
- AD = Distribution checking with tail sensitivity
- CI = Confidence Interval
