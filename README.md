# 📊 Statistics with Python | Data Analysis & Statistical Testing



<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-Numerical_Computing-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/SciPy-Scientific_Computing-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Seaborn-Statistical_Visualization-4C72B0?style=for-the-badge" />
</p>

<p align="center">
  <b>A Hands-On Journey Through Statistics, Probability, Data Analysis, and Hypothesis Testing Using Python.</b>
</p>

<p align="center">
  <a href="https://github.com/aditijamkar-04/Statistics">
    <img src="https://img.shields.io/badge/GitHub-Explore_Repository-181717?style=for-the-badge&logo=github" />
  </a>
</p>

---

## 📌 Overview

Statistics plays a fundamental role in Data Science, Machine Learning, and Artificial Intelligence. It helps us understand data, discover patterns, measure relationships, test assumptions, and make data-driven decisions.

This repository is a structured collection of my **hands-on Statistics practice using Python**.

Rather than learning concepts only through theory, I focus on implementing statistical methods, analyzing datasets, performing experiments, and interpreting results using Python libraries.

The repository progresses from foundational statistical concepts to probability distributions, exploratory data analysis, sampling techniques, and hypothesis testing.

**The goal is simple: Build strong statistical foundations through practical implementation.**

---

## 📊 Repository at a Glance

<p align="center">
  <img src="https://img.shields.io/badge/Python_Scripts-57-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Topic_Modules-4-purple?style=flat-square" />
  <img src="https://img.shields.io/badge/Datasets-9-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Cheat_Sheets-4-orange?style=flat-square" />
</p>

| Component | Details |
|---|---|
| Programming Language | Python 3.11 |
| Practice Scripts | 57 Python files |
| Learning Modules | 4 structured modules |
| Datasets | 9 CSV datasets |
| Revision Material | 4 Markdown cheat sheets |
| Core Libraries | NumPy, Pandas, SciPy |
| Visualization | Matplotlib, Seaborn |
| Version Control | Git and GitHub |

---

## 🗺️ Learning Roadmap

The repository is divided into four modules, following a progressive learning path.

<details open>
<summary><b>📊 Module 01 — Statistics Fundamentals (10 Scripts)</b></summary>

Understanding the mathematical foundation of Statistics and learning how to summarize data.

**Topics Covered:**

- Introduction to Statistics
- Population and Sample
- Types of Data and Variables
- Measures of Central Tendency
  - Mean, Median, and Mode
- Measures of Dispersion
  - Range, Variance, and Standard Deviation
- Percentiles and Probability
- Random Variables
- Probability Distributions
- Gaussian / Normal Distribution
- Probability Density Function (PDF)
- Cumulative Distribution Function (CDF)
- Skewness and Kurtosis
- Chebyshev's Inequality
- Central Limit Theorem (CLT)
- Q-Q Plot and Normality Checking

</details>

<details open>
<summary><b>📈 Module 02 — Data Analysis and Cleaning (22 Scripts)</b></summary>

Exploring real-world datasets, identifying patterns, understanding relationships, and preparing data for statistical analysis.

**Topics Covered:**

- Exploratory Data Analysis (EDA)
- Dataset Inspection
- Data Cleaning and Preprocessing
- Missing Value Analysis
- Univariate Analysis
- Bivariate Analysis
- Multivariate Analysis
- Data Visualization
- Outlier Detection and Analysis
- Feature Analysis
- Regression Analysis
- Covariance
- Pearson Correlation
- Spearman Rank Correlation
- Relationship Analysis Between Variables

**Practical Focus:** Working with datasets involving housing, insurance, used cars, breast cancer, and other data-analysis examples.

</details>

<details open>
<summary><b>🎲 Module 03 — Probability and Sampling (7 Scripts)</b></summary>

Understanding random events, probability distributions, sampling methods, and statistical estimation.

**Topics Covered:**

- Uniform Distribution
- Log-Normal Distribution
- Pareto Distribution
- Discrete Probability Distributions
- Bernoulli Distribution
- Binomial Distribution
- Random Variables
- Proportional Sampling
- Confidence Intervals
- Bootstrapping
- Empirical Bootstrapping
- Box-Cox Transformation
- Distribution Analysis using Q-Q Plots

**Practical Focus:** Understanding uncertainty, analyzing distributions, and estimating population parameters using sample data.

</details>

<details open>
<summary><b>🧪 Module 04 — Hypothesis Testing (18 Scripts)</b></summary>

Learning how to evaluate statistical assumptions, compare groups, and determine whether observed results are statistically significant.

**Topics Covered:**

- Hypothesis Testing Fundamentals
- Null Hypothesis (H₀)
- Alternative Hypothesis (H₁)
- Significance Level (α)
- P-Value Interpretation
- Permutation Testing
- Kolmogorov-Smirnov (KS) Test
- Anderson-Darling Test
- Chi-Square Test
- One-Way ANOVA
- Z-Test
  - One-Sample Z-Test
  - Two-Sample Z-Test
- T-Test
  - One-Sample T-Test
  - Two-Sample T-Test
- Statistical Distribution Comparison

**Practical Focus:** Applying statistical tests using manual implementations and SciPy, where covered in the practice scripts.

</details>

---

## 🧠 Statistical Concepts in Practice

Some important concepts explored in this repository and their practical applications:

| Statistical Concept | Practical Application |
|---|---|
| Mean and Median | Understanding average values and typical observations |
| Standard Deviation | Measuring data variability |
| Probability Distributions | Modeling uncertainty and random events |
| Central Limit Theorem | Understanding sampling distributions |
| Correlation | Measuring relationships between variables |
| Outlier Detection | Identifying unusual observations |
| Confidence Intervals | Estimating population parameters |
| Bootstrapping | Estimating uncertainty through resampling |
| Hypothesis Testing | Evaluating statistical claims |
| ANOVA | Comparing means across multiple groups |
| Chi-Square Test | Studying associations between categorical variables |
| KS Test | Comparing probability distributions |

---

## 💻 Practical Implementations

The repository focuses on applying statistical concepts through Python code.

### 1. Descriptive Statistical Analysis

Calculate important statistical measures using NumPy.

```python
import numpy as np

data = np.array([10, 20, 30, 40, 50])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Variance:", np.var(data))
print("Standard Deviation:", np.std(data))
print("25th Percentile:", np.percentile(data, 25))
```

### 2. Exploratory Data Analysis (EDA)

Use Pandas and visualization libraries to explore a dataset.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Datasets/iris.csv")

# Dataset overview
print(df.head())
print(df.shape)
print(df.info())

# Statistical summary
print(df.describe())

# Missing value analysis
print(df.isnull().sum())

# Distribution visualization
sns.histplot(data=df, x="sepal_length", kde=True)

plt.title("Sepal Length Distribution")
plt.show()
```

### 3. Hypothesis Testing — One-Sample T-Test

Use SciPy to test whether a sample mean differs significantly from a hypothesized population mean.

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

*Note: These are illustrative examples of techniques practiced in the repository. Actual statistical conclusions depend on the data, assumptions, and test design.*

---

## 📂 Dataset Collection

This repository includes 9 CSV datasets for hands-on statistical analysis and data exploration.

| Dataset | Practice Area |
|---|---|
| `AmesHousing.csv` | Housing data exploration and feature analysis |
| `breast-cancer.csv` | Feature distributions and statistical analysis |
| `insurance.csv` | Relationship and numerical data analysis |
| `iris.csv` | Statistical distributions and group comparisons |
| `laptop_data.csv` | Price distribution and transformation |
| `statistical_tests_practice_1000.csv` | Statistical testing practice |
| `statistics_practice.csv` | General statistical analysis |
| `train.csv` | Dataset inspection and exploration |
| `unclean_used_cars.csv` | Data cleaning and preprocessing |

**Dataset organization:** All CSV files are maintained in the central `Datasets/` directory.

---

## 📝 Statistical Cheat Sheets

Quick-reference notes are included to support revision and concept retention.

| File | Coverage |
|---|---|
| `01_Descriptive_Statistics.md` | Measures of central tendency and dispersion |
| `02_Probability_Distributions.md` | Probability distributions and their properties |
| `03_Hypothesis_Testing.md` | Hypothesis testing fundamentals |
| `04_Statistical_Tests_Comparison.md` | Comparison of statistical tests |

These cheat sheets provide a quick way to revisit important concepts while practicing or preparing for technical interviews.

---

## 🏗️ Repository Structure

```text
Statistics/
│
├── 01_Statistics_Fundamentals/
│   ├── 1. Statistics_Fundamentals.py
│   ├── 2. Central_Tendency_and_Dispersion.py
│   └── ... (10 Python scripts)
│
├── 02_Data_Analysis_and_Cleaning/
│   ├── 11. Data_Visualization.py
│   ├── 12. Exploratory_Data_Analysis.py
│   └── ... (22 Python scripts)
│
├── 03_Probability_and_Sampling/
│   ├── 32. Uniform_Distribution.py
│   ├── 33. Log_Normal_and_Pareto_Distribution.py
│   └── ... (7 Python scripts)
│
├── 04_Hypothesis_Testing/
│   ├── 39. Hypothesis_Testing_and_Permutation_Test.py
│   ├── 40. Kolmogorov_Smirnov_Test.py
│   └── ... (18 Python scripts)
│
├── Cheat_Sheets/
│   ├── 01_Descriptive_Statistics.md
│   ├── 02_Probability_Distributions.md
│   ├── 03_Hypothesis_Testing.md
│   └── 04_Statistical_Tests_Comparison.md
│
├── Datasets/
│   └── 9 CSV datasets
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Technology Stack

| Technology | Role in This Repository |
|---|---|
| **Python** | Core programming language |
| **NumPy** | Numerical operations and statistical calculations |
| **Pandas** | Data manipulation, cleaning, and analysis |
| **SciPy** | Statistical functions and hypothesis testing |
| **Matplotlib** | Data visualization |
| **Seaborn** | Statistical plots and visual analysis |
| **Jupyter Notebook** | Original learning and experimentation environment |
| **Git & GitHub** | Version control and project management |

---

## 🚀 Getting Started

Follow these steps to set up the repository locally.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/aditijamkar-04/Statistics.git

cd Statistics
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3 — Activate the Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4 — Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### Step 5 — Run a Python Script

Run commands from the repository root directory.

**Statistics Fundamentals:**

```powershell
python ".\01_Statistics_Fundamentals\1. Statistics_Fundamentals.py"
```

**Exploratory Data Analysis:**

```powershell
python ".\02_Data_Analysis_and_Cleaning\12. Exploratory_Data_Analysis.py"
```

**Hypothesis Testing:**

```powershell
python ".\04_Hypothesis_Testing\51. One_Sample_T_Test.py"
```

**Important:** Dataset paths are configured relative to the repository root. Run the scripts from that directory so that paths such as `Datasets/iris.csv` resolve correctly.

---

## 🎯 Learning Outcomes

Through this hands-on practice, I have developed and strengthened my understanding of:

- Descriptive and inferential statistics.
- Probability theory and random variables.
- Probability distributions and their applications.
- Data exploration and preprocessing.
- Missing value and outlier analysis.
- Statistical visualization and interpretation.
- Sampling distributions and the Central Limit Theorem.
- Confidence intervals and bootstrapping.
- Correlation and relationships between variables.
- Hypothesis testing and statistical decision-making.
- Implementing statistical techniques using Python libraries.

---

## 🔍 Key Takeaways

- Statistics helps transform raw data into meaningful insights.
- Understanding distributions is essential for analyzing data.
- Data visualization makes statistical patterns easier to interpret.
- Hypothesis testing provides a structured approach to evaluating assumptions.
- Statistical results must be interpreted with appropriate assumptions and context.

**My biggest learning:** Statistics is not just about formulas and calculations. It is about asking the right questions, understanding uncertainty, interpreting evidence, and making reliable data-driven decisions.

---

## 🔮 Future Enhancements

- Add more real-world statistical case studies.
- Expand practical implementations of advanced statistical tests.
- Include additional probability distributions.
- Add more interactive data visualizations.
- Explore statistical concepts used in Machine Learning.
- Include more end-to-end statistical analysis projects.

---

## 👩‍💻 About

This repository is part of my learning journey in **Artificial Intelligence and Data Science**.

I built it to strengthen my statistical foundations through practical Python implementations, dataset analysis, experimentation, and revision notes.

It serves as a learning reference for Statistics and a foundation for further exploration of Machine Learning and Data Science.

**Thank you for visiting! ⭐**

If you find this repository helpful, consider giving it a star.

---

<p align="center">
  <b>Learning Statistics One Concept at a Time. 📊</b>
</p>
