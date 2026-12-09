
"""
Statistics Practice
Source notebook: 11. Relationship between the Random variables.ipynb

Topic: Laptop Price Distribution and QQ Plot Analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


"""1. Load Laptop Dataset"""

df = pd.read_csv("Datasets/laptop_data.csv")

df

df.columns


"""2. Laptop Price Distribution"""

sns.histplot(df["Price"], kde=True)
plt.show()


"""3. Log Transformation of Laptop Price"""

log_data = np.log(df["Price"])

sns.histplot(log_data, kde=True)
plt.show()


"""4. Check Log-Normal Distribution using QQ Plot

For log-normal data, the original observations are compared
with a theoretical log-normal distribution.

The logarithm of the observations should approximately
follow a normal distribution.
"""

stats.probplot(
    df["Price"],
    sparams=(1,),
    dist="lognorm",
    plot=plt
)

plt.title("Laptop Price - Log-Normal QQ Plot")
plt.show()


"""5. Generate Random Log-Normal Data

np.random.lognormal() generates random values following
a log-normal distribution.

Parameters:

mean = Mean of the underlying normal distribution.
sigma = Standard deviation of the underlying normal distribution.
size = Number of random observations.
"""

data = np.random.lognormal(
    mean=0.0,
    sigma=1.0,
    size=1000
)

data


"""6. Apply Log Transformation"""

log_data = np.log(data)


"""7. Visualize Log-Normal Data"""

sns.histplot(data, kde=True)
plt.title("Log-Normal Distribution")
plt.show()


"""8. QQ Plot of Log-Transformed Data

If the original data follows a log-normal distribution,
its logarithm should approximately follow a normal distribution.

The QQ plot compares the log-transformed data
with a theoretical normal distribution.
"""

stats.probplot(
    log_data,
    dist="norm",
    plot=plt
)

plt.title("QQ Plot of Log-Transformed Data")
plt.show()
