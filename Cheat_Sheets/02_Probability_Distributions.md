
# Probability Distributions – Cheat Sheet

## 1. What is Probability?

Probability measures the likelihood of an event occurring.

Formula:

P(A) = Number of favourable outcomes / Total outcomes

Range:

0 <= P(A) <= 1

- 0 = Impossible event
- 1 = Certain event
- 0.5 = Equal chance

---

## 2. Random Variables

A random variable is a variable whose value depends on
the outcome of a random experiment.

### Types

1. Discrete Random Variable
   - Takes countable values.
   - Example: Number of heads in coin tosses.

2. Continuous Random Variable
   - Takes values over a continuous range.
   - Example: Height, weight, delivery time.

---

## 3. Probability Mass Function (PMF)

PMF gives the probability of each possible value
of a discrete random variable.

Properties:

- P(X = x) >= 0
- Sum of all probabilities = 1

Example:

For a fair coin:

P(Head) = 0.5
P(Tail) = 0.5

---

## 4. Probability Density Function (PDF)

PDF describes the probability density of a continuous
random variable.

Properties:

- PDF is non-negative.
- Total area under the curve = 1.
- Probability over an interval is the area under the PDF.

Important:

For a continuous random variable:

P(X = a) = 0

---

## 5. Cumulative Distribution Function (CDF)

CDF gives the probability that a random variable
is less than or equal to a particular value.

Formula:

F(x) = P(X <= x)

Python:

```python
from scipy.stats import norm

print(norm.cdf(1))
```

---

## 6. Expected Value and Variance

### Expected Value

Expected value is the theoretical average value
of a random variable.

Discrete:

E(X) = Σ x * P(X=x)

### Variance

Variance measures the spread of a random variable.

Var(X) = E[(X - E(X))²]

Alternative formula:

Var(X) = E(X²) - [E(X)]²

---

## 7. Uniform Distribution

In a continuous uniform distribution, every value
within a fixed interval has equal probability density.

Notation:

X ~ Uniform(a, b)

PDF:

f(x) = 1 / (b-a), for a <= x <= b

Mean:

E(X) = (a+b)/2

Variance:

Var(X) = (b-a)²/12

Python:

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import uniform

data = uniform.rvs(
    loc=0,
    scale=10,
    size=1000
)

plt.hist(data, bins=30, density=True)
plt.show()
```

---

## 8. Bernoulli Distribution

A Bernoulli distribution represents one experiment
with exactly two possible outcomes.

Example:
- Success = 1
- Failure = 0

Notation:

X ~ Bernoulli(p)

PMF:

P(X=x) = p^x * (1-p)^(1-x)

Mean:

E(X) = p

Variance:

Var(X) = p(1-p)

Python:

```python
from scipy.stats import bernoulli

data = bernoulli.rvs(
    p=0.5,
    size=100
)

print(data)
```

---

## 9. Binomial Distribution

A Binomial distribution represents the number of
successes in n independent Bernoulli trials.

Notation:

X ~ Binomial(n, p)

PMF:

P(X=k) = C(n,k) * p^k * (1-p)^(n-k)

Mean:

E(X) = np

Variance:

Var(X) = np(1-p)

Python:

```python
from scipy.stats import binom

probability = binom.pmf(
    k=3,
    n=10,
    p=0.5
)

print(probability)
```

---

## 10. Normal (Gaussian) Distribution

A Normal distribution is a continuous, symmetric,
bell-shaped probability distribution.

Notation:

X ~ N(μ, σ²)

Where:
- μ = Population mean
- σ = Population standard deviation
- σ² = Population variance

Properties:

- Mean = Median = Mode
- Skewness = 0
- Excess kurtosis = 0
- Symmetrical around the mean.

### Empirical Rule

- Approximately 68% observations lie within ±1 SD.
- Approximately 95% observations lie within ±2 SD.
- Approximately 99.7% observations lie within ±3 SD.

Python:

```python
import numpy as np
import matplotlib.pyplot as plt

data = np.random.normal(
    loc=50,
    scale=10,
    size=1000
)

plt.hist(data, bins=30, density=True)
plt.show()
```

---

## 11. Standard Normal Distribution

A standard normal distribution has:

Mean = 0

Standard Deviation = 1

Z-score:

Z = (X - μ) / σ

Python:

```python
from scipy.stats import norm

print(norm.cdf(1.96))
print(norm.ppf(0.975))
```

---

## 12. Central Limit Theorem (CLT)

CLT states that the sampling distribution of the sample
mean approaches a normal distribution as sample size
becomes sufficiently large, under suitable conditions.

Important:

- Population distribution need not be normal.
- Samples should be independent and identically distributed
  in the standard setting.
- Population variance should be finite.

Mean of sampling distribution:

E(X̄) = μ

Standard Error:

SE = σ / √n

Where:
- σ = Population standard deviation
- n = Sample size

Python:

```python
import numpy as np

population = np.random.exponential(
    scale=10,
    size=10000
)

sample_means = []

for i in range(1000):

    sample = np.random.choice(
        population,
        size=30,
        replace=True
    )

    sample_means.append(np.mean(sample))
```

---

## 13. Log-Normal Distribution

A random variable X follows a log-normal distribution
if its natural logarithm follows a normal distribution.

If:

ln(X) ~ N(μ, σ²)

Then X is log-normally distributed.

Properties:

- Values are positive.
- Distribution is generally right-skewed.
- Common in income, prices and biological measurements.

Python:

```python
import numpy as np

data = np.random.lognormal(
    mean=2,
    sigma=0.5,
    size=1000
)
```

Important:

The mean and sigma parameters of
np.random.lognormal() refer to the underlying
normal distribution of log(X), not the arithmetic
mean and standard deviation of X.

---

## 14. Pareto Distribution

Pareto distribution is a heavy-tailed distribution.

It is used to model situations where a small number
of observations account for a large proportion
of the total value.

Example:
- Wealth distribution
- Large insurance claims
- Website traffic

Parameters:

- xm = Minimum scale value
- alpha = Shape parameter

For X >= xm:

PDF:

f(x) = alpha * xm^alpha / x^(alpha+1)

Mean:

E(X) = alpha*xm / (alpha-1), if alpha > 1

Variance:

Var(X) = alpha*xm² / ((alpha-1)²*(alpha-2)),
if alpha > 2

---

## 15. Probability Distributions Comparison

| Distribution | Type | Common Example |
|---|---|---|
| Uniform | Continuous | Random value in an interval |
| Bernoulli | Discrete | One coin toss |
| Binomial | Discrete | Number of heads in 10 tosses |
| Normal | Continuous | Measurement errors |
| Log-Normal | Continuous | Income and prices |
| Pareto | Continuous | Wealth distribution |

---

## 16. Important Python Functions

| Function | Purpose |
|---|---|
| norm.pdf() | Normal PDF |
| norm.cdf() | Normal CDF |
| norm.ppf() | Normal inverse CDF |
| binom.pmf() | Binomial PMF |
| bernoulli.pmf() | Bernoulli PMF |
| uniform.pdf() | Uniform PDF |
| np.random.normal() | Generate normal random values |
| np.random.uniform() | Generate uniform random values |
| np.random.choice() | Random sampling |

---

## 17. Interview Questions

### Q1. What is a random variable?

A random variable assigns a numerical value to each
outcome of a random experiment.

### Q2. Difference between PMF and PDF?

PMF gives probabilities for discrete random variables.
PDF describes probability density for continuous
random variables.

### Q3. What is CDF?

CDF gives the probability that a random variable
is less than or equal to a specified value.

### Q4. What is the Central Limit Theorem?

CLT states that the sampling distribution of the sample
mean approaches a normal distribution under suitable
conditions as sample size increases.

### Q5. Difference between Bernoulli and Binomial?

Bernoulli represents one trial with two possible outcomes.
Binomial represents the number of successes in multiple
independent Bernoulli trials.

### Q6. What is a Z-score?

A Z-score measures how many standard deviations
an observation is away from the mean.

### Q7. What is a Log-Normal Distribution?

A distribution in which the logarithm of the random
variable follows a normal distribution.

---

## Quick Revision

- PMF = Discrete probability
- PDF = Continuous probability density
- CDF = Cumulative probability
- Bernoulli = One trial
- Binomial = Multiple independent trials
- Normal = Bell-shaped distribution
- Uniform = Equal density over an interval
- CLT = Sampling mean approaches normality
- Log-Normal = Logarithm follows normal distribution
- Pareto = Heavy-tailed distribution
- Z-score = Standardized distance from mean
- Standard Error = σ / √n
