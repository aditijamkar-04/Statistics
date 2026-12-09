
# Descriptive Statistics – Cheat Sheet

## 1. What is Statistics?

Statistics is the process of collecting, organizing, analyzing,
interpreting and presenting data.

### Types of Statistics

1. Descriptive Statistics
   - Summarizes and describes data.
   - Example: Mean, Median, Mode, Standard Deviation.

2. Inferential Statistics
   - Uses sample data to make conclusions about a population.
   - Example: Hypothesis Testing, Confidence Intervals.

---

## 2. Population vs Sample

| Population | Sample |
|---|---|
| Complete group of observations | Subset of population |
| Represented by N | Represented by n |
| Population mean = μ | Sample mean = x̄ |
| Population SD = σ | Sample SD = s |

Example:

Population: All students in a college.

Sample: 50 students selected from that college.

---

## 3. Measures of Central Tendency

Central tendency identifies the central or typical value
of a dataset.

### Mean

Mean is the average of all observations.

Formula:

Mean = Sum of observations / Number of observations

Python:

```python
import numpy as np

data = [10, 20, 30, 40, 50]

print(np.mean(data))
```

Output: 30.0

### Median

Median is the middle value after sorting the data.

- Odd number of observations: Middle value.
- Even number of observations: Average of two middle values.

Python:

```python
print(np.median(data))
```

Output: 30.0

### Mode

Mode is the most frequently occurring value.

Python:

```python
from scipy import stats

data = [10, 20, 20, 30, 40]

print(stats.mode(data))
```

Output: Mode = 20

### When to use?

| Measure | Suitable situation |
|---|---|
| Mean | Data without extreme outliers |
| Median | Data with outliers or skewness |
| Mode | Most frequent category or value |

---

## 4. Measures of Dispersion

Dispersion measures how spread out the observations are.

### Range

Range = Maximum value - Minimum value

```python
data = [10, 20, 30, 40, 50]

print(max(data) - min(data))
```

Output: 40

### Variance

Variance measures the average squared deviation
from the mean.

Population Variance:

σ² = Σ(x - μ)² / N

Sample Variance:

s² = Σ(x - x̄)² / (n - 1)

Python:

```python
import numpy as np

data = [10, 20, 30, 40, 50]

print(np.var(data))          # Population variance
print(np.var(data, ddof=1))  # Sample variance
```

### Standard Deviation

Standard deviation is the square root of variance.

Population SD:

σ = √(Σ(x - μ)² / N)

Sample SD:

s = √(Σ(x - x̄)² / (n - 1))

Python:

```python
print(np.std(data))
print(np.std(data, ddof=1))
```

### Interquartile Range (IQR)

IQR measures the spread of the middle 50% of data.

IQR = Q3 - Q1

Where:
- Q1 = 25th percentile
- Q3 = 75th percentile

```python
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)

iqr = q3 - q1

print(iqr)
```

### Coefficient of Variation (CV)

CV measures relative variability.

CV = (Standard Deviation / Mean) × 100

Useful when comparing variability between datasets
with different scales or means.

---

## 5. Percentiles and Quartiles

Percentile indicates the value below which a given
percentage of observations falls.

| Measure | Meaning |
|---|---|
| Q1 | 25th percentile |
| Q2 | 50th percentile (Median) |
| Q3 | 75th percentile |
| Q4 | Upper end of the dataset |

Python:

```python
import numpy as np

data = [10, 20, 30, 40, 50, 60, 70]

print(np.percentile(data, 25))
print(np.percentile(data, 50))
print(np.percentile(data, 75))
```

---

## 6. Skewness

Skewness measures the asymmetry of a distribution.

### Types

1. Symmetrical Distribution
   - Skewness approximately 0.
   - Mean ≈ Median ≈ Mode.

2. Positive Skewness (Right Skewed)
   - Long tail on the right.
   - Generally Mean > Median.

3. Negative Skewness (Left Skewed)
   - Long tail on the left.
   - Generally Mean < Median.

Python:

```python
from scipy.stats import skew

data = [10, 20, 30, 40, 100]

print(skew(data))
```

---

## 7. Kurtosis

Kurtosis describes the tail heaviness of a distribution
relative to a normal distribution.

### Types

1. Mesokurtic
   - Excess kurtosis = 0.
   - Normal distribution reference.

2. Leptokurtic
   - Excess kurtosis > 0.
   - Heavier tails than normal distribution.

3. Platykurtic
   - Excess kurtosis < 0.
   - Lighter tails than normal distribution.

Python:

```python
from scipy.stats import kurtosis

data = [10, 20, 30, 40, 50]

print(kurtosis(data))
```

Note:
SciPy kurtosis() uses Fisher's definition by default,
which returns excess kurtosis.

---

## 8. Outlier Detection

Outliers are observations that differ significantly
from the general pattern of the data.

### IQR Method

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Values outside these bounds are potential outliers.

```python
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = [
    x for x in data
    if x < lower_bound or x > upper_bound
]

print(outliers)
```

### Z-Score Method

Z = (x - mean) / standard deviation

A common rule is:
- Z > 3
- Z < -3

These observations may be potential outliers.

---

## 9. Data Visualization

| Plot | Purpose |
|---|---|
| Histogram | Frequency distribution |
| Box Plot | Median, quartiles and outliers |
| KDE Plot | Estimated probability density |
| Violin Plot | Distribution and density |
| Scatter Plot | Relationship between two numerical variables |

Python:

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.histplot(data, kde=True)
plt.show()

sns.boxplot(x=data)
plt.show()
```

---

## 10. Important Python Libraries

| Library | Purpose |
|---|---|
| NumPy | Numerical calculations |
| Pandas | Data manipulation |
| SciPy | Statistical functions |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

---

## 11. Interview Questions

### Q1. What is the difference between Mean and Median?

Mean is the average of observations, whereas Median is
the middle value after sorting.

### Q2. Why is Median preferred over Mean when data contains outliers?

Median is less affected by extreme values than Mean.

### Q3. What is the difference between Variance and Standard Deviation?

Variance measures average squared deviations.
Standard Deviation is the square root of Variance.

### Q4. What is IQR?

IQR is the difference between the third and first quartiles.
It represents the spread of the middle 50% of observations.

### Q5. What is Skewness?

Skewness measures the asymmetry of a distribution.

### Q6. What is Kurtosis?

Kurtosis describes the tail heaviness of a distribution.

### Q7. What is an Outlier?

An outlier is an observation that is unusually far
from the general pattern of the data.

---

## Quick Revision

- Mean = Average
- Median = Middle value
- Mode = Most frequent value
- Range = Maximum - Minimum
- Variance = Average squared deviation
- Standard Deviation = √Variance
- IQR = Q3 - Q1
- Skewness = Asymmetry
- Kurtosis = Tail heaviness
- Outlier = Unusual observation
