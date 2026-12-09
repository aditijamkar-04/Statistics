# 📊 Statistics Practice – Python, Data Analysis and Statistical Testing

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Statistical_Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-Scientific_Computing-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-Data_Visualization-4C72B0?style=for-the-badge)

**Learn Statistics through Python, practical coding, real-world datasets, and statistical experiments.**

A structured Statistics practice repository covering statistical fundamentals, probability distributions, exploratory data analysis, data cleaning, sampling techniques, hypothesis testing, and statistical tests using Python.

This repository contains practical Python implementations, hands-on dataset analysis, and revision cheat sheets to strengthen statistical concepts for Data Science and Machine Learning.

🔗 **GitHub Repository:** [Statistics](https://github.com/aditijamkar-04/Statistics)

---

## 🌟 Project Overview

Statistics is one of the fundamental building blocks of Data Science and Machine Learning.

Understanding statistical concepts helps us analyze data, identify patterns, measure relationships, make predictions, and draw meaningful conclusions.

I created this repository to develop a practical understanding of Statistics by implementing concepts using Python instead of relying only on theoretical explanations.

The repository follows a structured learning approach, starting with basic statistical concepts and progressing towards probability distributions, data analysis, sampling, and hypothesis testing.

It combines mathematical concepts, Python programming, data visualization, and statistical analysis in one place.

---

## ✨ Repository Highlights

| Category | Description |
|---|---|
| 📁 Python Scripts | 57 practical Python scripts |
| 📊 Statistical Fundamentals | Mean, median, mode, variance, standard deviation, and more |
| 📈 Data Analysis | Univariate, bivariate, and multivariate analysis |
| 🎲 Probability | Random variables and probability distributions |
| 🧹 Data Cleaning | Missing values, outliers, and data preprocessing |
| 🧪 Hypothesis Testing | Z-test, T-test, Chi-square, ANOVA, and more |
| 📂 Datasets | 9 CSV datasets for practical analysis |
| 📝 Cheat Sheets | 4 statistical revision cheat sheets |
| 📉 Visualization | Matplotlib and Seaborn |

---

## 📚 Topics Covered

### 1. 📊 Statistics Fundamentals

Learn the basic concepts required to understand and summarize datasets.

- Introduction to Statistics
- Types of Data and Variables
- Measures of Central Tendency
- Mean, Median, and Mode
- Measures of Dispersion
- Variance and Standard Deviation
- Percentiles and Probability
- Random Variables
- Gaussian Distribution
- Probability Density Function (PDF)
- Cumulative Distribution Function (CDF)
- Skewness and Kurtosis
- Chebyshev's Inequality
- Central Limit Theorem (CLT)
- Q-Q Plot and Gaussian Distribution Checking

### 2. 📈 Data Analysis and Cleaning

Explore datasets, understand relationships between variables, and prepare data for analysis.

- Exploratory Data Analysis (EDA)
- Data Inspection and Cleaning
- Univariate Analysis
- Bivariate Analysis
- Multivariate Analysis
- Data Visualization
- Missing Value Analysis
- Outlier Detection
- Feature Analysis
- Covariance
- Pearson Correlation
- Spearman Correlation
- Regression and Data Analysis

### 3. 🎲 Probability and Sampling

Understand probability concepts and commonly used probability distributions.

- Uniform Distribution
- Normal Distribution
- Log-Normal Distribution
- Pareto Distribution
- Discrete Probability Distributions
- Bernoulli Distribution
- Binomial Distribution
- Random Sampling
- Proportional Sampling
- Box-Cox Transformation
- Confidence Intervals
- Bootstrapping
- Empirical Bootstrapping
- Q-Q Plot Analysis

### 4. 🧪 Hypothesis Testing

Learn how to test assumptions and draw conclusions using statistical methods.

- Hypothesis Testing Fundamentals
- Null and Alternative Hypotheses
- P-value and Significance Level
- Permutation Test
- Kolmogorov-Smirnov (KS) Test
- Chi-Square Test
- One-Way ANOVA
- Z-Test
  - One-Sample Z-Test
  - Two-Sample Z-Test
- T-Test
  - One-Sample T-Test
  - Two-Sample T-Test
- Anderson-Darling Test
- Statistical Distribution Comparison

---

## 📂 Repository Structure

The repository is organized into four major topic folders, datasets, and cheat sheets.

```text
Statistics/
│
├── 01_Statistics_Fundamentals/
│   └── 10 Python scripts
│
├── 02_Data_Analysis_and_Cleaning/
│   └── 22 Python scripts
│
├── 03_Probability_and_Sampling/
│   └── 7 Python scripts
│
├── 04_Hypothesis_Testing/
│   └── 18 Python scripts
│
├── Cheat_Sheets/
│   ├── 01_Descriptive_Statistics.md
│   ├── 02_Probability_Distributions.md
│   ├── 03_Hypothesis_Testing.md
│   └── 04_Statistical_Tests_Comparison.md
│
├── Datasets/
│   ├── AmesHousing.csv
│   ├── breast-cancer.csv
│   ├── insurance.csv
│   ├── iris.csv
│   ├── laptop_data.csv
│   ├── statistical_tests_practice_1000.csv
│   ├── statistics_practice.csv
│   ├── train.csv
│   └── unclean_used_cars.csv
│
├── .gitignore
├── README.md
└── requirements.txt
```

**Total: 73 tracked files**

- 57 Python scripts
- 9 CSV datasets
- 4 Markdown cheat sheets
- 3 root-level project files

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Numerical Computing | NumPy |
| Data Manipulation | Pandas |
| Scientific Computing | SciPy |
| Data Visualization | Matplotlib, Seaborn |
| Dataset Format | CSV |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 📊 Datasets

This repository includes multiple datasets to practice statistical analysis and data preprocessing.

| Dataset | Purpose |
|---|---|
| `iris.csv` | Statistical analysis and distribution comparison |
| `breast-cancer.csv` | Feature analysis and statistical exploration |
| `insurance.csv` | Data analysis and relationship exploration |
| `AmesHousing.csv` | Housing data analysis and feature cleaning |
| `laptop_data.csv` | Price distribution and transformation analysis |
| `statistics_practice.csv` | General statistical practice |
| `statistical_tests_practice_1000.csv` | Hypothesis testing practice |
| `train.csv` | Dataset exploration and analysis |
| `unclean_used_cars.csv` | Data cleaning and preprocessing |

---

## 🧪 Practical Implementation

The concepts are implemented using Python libraries and statistical techniques.

### Example 1: Descriptive Statistics

```python
import numpy as np

data = [10, 20, 30, 40, 50]

mean = np.mean(data)
median = np.median(data)
variance = np.var(data)
std_deviation = np.std(data)

print("Mean:", mean)
print("Median:", median)
print("Variance:", variance)
print("Standard Deviation:", std_deviation)
```

### Example 2: Exploratory Data Analysis

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Datasets/iris.csv")

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())

sns.histplot(data=df, x="sepal_length", kde=True)
plt.title("Sepal Length Distribution")
plt.show()
```

### Example 3: Hypothesis Testing

```python
from scipy import stats

sample = [52, 54, 53, 55, 51, 56, 54, 52]

t_statistic, p_value = stats.ttest_1samp(
    sample,
    popmean=50
)

print("T-Statistic:", t_statistic)
print("P-Value:", p_value)

if p_value < 0.05:
    print("Reject the Null Hypothesis")
else:
    print("Fail to Reject the Null Hypothesis")
```

*These are illustrative examples of the techniques practiced in this repository.*

---

## 📝 Statistical Cheat Sheets

Four Markdown cheat sheets are included for quick revision.

| Cheat Sheet | Topics |
|---|---|
| Descriptive Statistics | Central tendency, dispersion, and summary statistics |
| Probability Distributions | Common probability distributions and their properties |
| Hypothesis Testing | Hypothesis testing concepts and procedures |
| Statistical Tests Comparison | Comparison of commonly used statistical tests |

These notes are useful for revising concepts during Data Science learning and technical interview preparation.

---

## 🚀 Getting Started

Follow these steps to run the Python scripts locally.

### 1. Clone the Repository

```bash
git clone https://github.com/aditijamkar-04/Statistics.git

cd Statistics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run a Python Script

Run scripts from the repository root directory.

```bash
python ".\01_Statistics_Fundamentals\1. Statistics_Fundamentals.py"
```

For example, to run Exploratory Data Analysis:

```bash
python ".\02_Data_Analysis_and_Cleaning\12. Exploratory_Data_Analysis.py"
```

**Note:** Dataset paths in the scripts are configured relative to the repository root. Run the scripts from the root directory for the expected dataset paths to work.

---

## 🧠 Learning Outcomes

Working on this repository helped me strengthen my understanding of:

- Descriptive and inferential statistics.
- Probability theory and probability distributions.
- Statistical measures and mathematical concepts.
- Data exploration and preprocessing.
- Missing value handling and outlier analysis.
- Data visualization and interpretation.
- Sampling techniques and confidence intervals.
- Hypothesis testing and statistical decision-making.
- Implementing statistical methods using Python.
- Working with NumPy, Pandas, SciPy, Matplotlib, and Seaborn.

**My biggest takeaway:** Statistics is not just about calculating numbers. It is about understanding data, identifying patterns, testing assumptions, and making data-driven decisions.

---

## 🔮 Future Improvements

- Add more real-world datasets for statistical practice.
- Include additional statistical tests and implementations.
- Add practical case studies based on real-world scenarios.
- Expand statistical visualization examples.
- Add more advanced statistical concepts.
- Improve documentation with additional examples and explanations.

---

## 👩‍💻 About This Repository

This repository is part of my continuous learning journey in Artificial Intelligence and Data Science.

I created it to strengthen my statistical foundation through hands-on Python implementations, dataset exploration, and practical exercises.

It serves as a reference for revising Statistics concepts and building a strong foundation for Machine Learning and Data Science.

**Thanks for visiting! ⭐ If you find this repository useful, feel free to explore it and give it a star.**
