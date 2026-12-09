
"""
Statistics Practice
Source notebook: 11. Relationship between the Random variables.ipynb
Date: 3rd and 4th November 2026

Topic: Relationship Between Random Variables
"""


"""1. Random Variables and Their Relationship

A random variable is a function that assigns numerical values
to the outcomes of a random experiment.

Let X and Y be two continuous random variables.

Example:
X = Height of a student in cm
Y = Weight of a student in kg

We want to understand how X and Y are related.

Possible relationships:

1. X increases -> Y increases.
2. X decreases -> Y decreases.
3. X increases -> Y decreases.
4. X decreases -> Y increases.

Three statistical measures are used to quantify relationships:

1. Covariance
2. Pearson Coefficient of Correlation (PCC)
3. Spearman Rank Correlation
"""


"""2. Covariance

Covariance measures how two variables move together.

Formula:

Cov(X, Y) = (1/n) * sum((Xi - mean(X)) * (Yi - mean(Y)))

Interpretation:

Cov(X, Y) > 0 -> Positive relationship
Cov(X, Y) < 0 -> Negative relationship
Cov(X, Y) = 0 -> No linear relationship detected

Properties:

Cov(X, X) = Variance(X)
Cov(Y, Y) = Variance(Y)

Limitations:

1. Covariance does not tell us the strength of the relationship
   using a standardized scale.

2. Its value depends on the measurement units of X and Y.

3. Covariance may fail to capture nonlinear relationships.

Example:
If Y = X^2 and X is symmetrically distributed around zero,
covariance can be zero even though X and Y are related.
"""


"""Positive Covariance Example"""

X_positive = np.array([1, 2, 3, 4, 5])
Y_positive = np.array([2, 4, 6, 8, 10])

cov_positive = np.cov(
    X_positive,
    Y_positive,
    ddof=0
)[0, 1]

print("Positive Covariance:", cov_positive)


"""Negative Covariance Example"""

X_negative = np.array([1, 2, 3, 4, 5])
Y_negative = np.array([10, 8, 6, 4, 2])

cov_negative = np.cov(
    X_negative,
    Y_negative,
    ddof=0
)[0, 1]

print("Negative Covariance:", cov_negative)


"""3. Pearson Coefficient of Correlation (PCC)

Pearson correlation measures the strength and direction
of a linear relationship between two variables.

Formula:

PCC(X, Y) = Cov(X, Y) / (SD(X) * SD(Y))

Range:

-1 <= PCC <= +1

Interpretation:

PCC > 0 -> Positive linear correlation
PCC < 0 -> Negative linear correlation
PCC = 0 -> No linear correlation

Properties:

1. PCC is independent of measurement units.
2. PCC does not depend on the slope of the relationship.
3. PCC works well for linear relationships.
4. PCC may not capture nonlinear relationships.

Standard deviation measures the spread or variability
of the data.
"""


"""Pearson Correlation Example"""

X = np.array([160, 166, 184, 190, 168])
Y = np.array([58, 60, 59, 80, 74])

pearson_result = stats.pearsonr(X, Y)

print("Pearson Correlation:", pearson_result.statistic)


"""4. Spearman Rank Correlation

Spearman rank correlation measures the strength and direction
of a monotonic relationship between two variables.

Instead of calculating Pearson correlation on actual values,
we calculate Pearson correlation on their ranks.

Steps:

1. Sort X in ascending order and assign ranks.
2. Sort Y in ascending order and assign ranks.
3. Calculate Pearson correlation between the ranks.

Interpretation:

Positive value -> Positive monotonic relationship
Negative value -> Negative monotonic relationship
Zero value -> No monotonic correlation detected

Spearman correlation can capture monotonic nonlinear
relationships and is more robust to outliers than Pearson
correlation in many situations.
"""


"""Types of Monotonic Relationships

1. Strictly Monotonically Increasing:

   Xi+1 > Xi
   Yi+1 > Yi

2. Monotonically Increasing:

   Xi+1 >= Xi
   Yi+1 >= Yi

3. Strictly Monotonically Decreasing:

   Xi+1 < Xi
   Yi+1 < Yi

4. Monotonically Decreasing:

   Xi+1 <= Xi
   Yi+1 <= Yi
"""


"""Spearman Rank Correlation Example"""

X = np.array([168, 174, 180, 184, 190, 155])
Y = np.array([60, 58, 74, 55, 80, 65])

spearman_result = stats.spearmanr(X, Y)

print("Spearman Rank Correlation:", spearman_result.statistic)


"""Rank Calculation Example"""

rank_X = stats.rankdata(X)
rank_Y = stats.rankdata(Y)

print("Rank of X:", rank_X)
print("Rank of Y:", rank_Y)


"""Pearson vs Spearman Comparison"""

pearson_result = stats.pearsonr(X, Y)
spearman_result = stats.spearmanr(X, Y)

print("Pearson Correlation:", pearson_result.statistic)
print("Spearman Correlation:", spearman_result.statistic)


"""Correlation Does Not Imply Causation

Correlation does not prove that one variable causes another.

Possible explanations:

1. X causes Y.
2. Y causes X.
3. A third variable influences both X and Y.

Applications of Correlation:

1. Salary and house size.
2. Years of education and income.
3. Drug dosage and blood pressure.
4. Time spent on an e-commerce website and money spent
   on products.
"""
