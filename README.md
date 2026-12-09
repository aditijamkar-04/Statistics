
# Statistics Practice

A structured collection of 57 Python practice scripts covering Statistics, Probability, Data Analysis, Data Visualization, and Hypothesis Testing.

This repository includes practical implementations, datasets, and concise cheat sheets to strengthen statistical concepts and support Data Science and Machine Learning learning.

## Repository Structure

```text
Statistics/
|
|-- 01_Statistics_Fundamentals/       # 10 Python files
|-- 02_Data_Analysis_and_Cleaning/    # 22 Python files
|-- 03_Probability_and_Sampling/      # 7 Python files
|-- 04_Hypothesis_Testing/            # 18 Python files
|
|-- Cheat_Sheets/                     # Statistical reference notes
|-- Datasets/                         # 9 CSV datasets
|
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## Topics Covered

### 1. Statistics Fundamentals
- Descriptive Statistics
- Measures of Central Tendency and Dispersion
- Random Variables
- Gaussian Distribution
- Chebyshev's Theorem

### 2. Data Analysis and Cleaning
- Exploratory Data Analysis (EDA)
- Data Cleaning and Preprocessing
- Univariate and Bivariate Analysis
- Data Visualization
- Relationship Analysis

### 3. Probability and Sampling
- Probability Distributions
- Pareto Distribution
- Discrete Probability Distributions
- Empirical Bootstrapping
- Sampling Techniques

### 4. Hypothesis Testing
- Hypothesis Testing Fundamentals
- Z-Test and T-Test
- Chi-Square Test
- ANOVA Test
- Kolmogorov-Smirnov (KS) Test
- Anderson-Darling Test
- Permutation Test
- Proportional Sampling

## Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Statistics

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/aditijamkar-04/Statistics.git
cd Statistics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running Python Scripts

Run scripts from the project root directory.

Example:

```bash
python ".\02_Data_Analysis_and_Cleaning\12. Exploratory_Data_Analysis.py"
```

## Datasets

The `Datasets/` directory contains 9 CSV files used for statistical analysis and practical exercises.

Dataset paths in the scripts are referenced relative to the project root.

## Cheat Sheets

The `Cheat_Sheets/` directory contains quick reference notes for:

- Descriptive Statistics
- Probability Distributions
- Hypothesis Testing
- Statistical Tests Comparison

## Practice Notes

- Python scripts are organized into topic-wise folders.
- Original notebook order is preserved in numbered filenames.
- Markdown and raw notebook notes are retained as Python comments.
- Notebook outputs and checkpoint files are not included.
- Incomplete or invalid source code sections are retained as comments with TODO markers where applicable.
