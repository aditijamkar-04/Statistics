
"""
Statistics Practice
Source notebook: 4. Data Visualization, EDA, Univariate Analysis.ipynb

Topic: Data Visualization
Date: 24th October 2026

Data visualization:
- It is techniques to understand data in a visual way.
- It will give a better understanding of data.

We are having two core data visualization libraries:

1. Matplotlib:
- It is a core visualization library in Python.
- Matplotlib contains a submodule called pyplot.
- Pyplot is similar to MATLAB graph module.

Syntax:
    import matplotlib.pyplot as plt

    import     -> keyword
    matplotlib -> library
    pyplot     -> submodule
    plt        -> alias

2. Seaborn:
- Seaborn is built on top of Matplotlib.
- Matplotlib is a kind of abstraction to Seaborn.
- Whatever we can do in Matplotlib, the same thing
  we can also do in Seaborn in a better way.

Syntax:
    import seaborn as sns

Dataset ---> ML

Supervised ML:
1. Regression ---> Predicting a real value.
2. Classification ---> Predicting a category.

Key:
Always take a target column into consideration.

1. Line Plot:
- It is used when two columns are numerical.
- It is used to find the relationship between columns.
"""

import numpy as np
import matplotlib.pyplot as plt


"""
Example 1:
Draw a graph between x and x squared.
"""

x = np.array([1, 2, 3, 4, 5])
y = np.array([1, 4, 9, 16, 25])

plt.xlabel("x_values")
plt.ylabel("squares_of_x")
plt.title("Graph between x and x_square")
plt.plot(x, y)
plt.show()


"""
Example 2:
Draw a graph for y = 2x + 1.
"""

x = np.array([1, 2, 3, 4, 5])
y = 2 * x + 1

plt.xlabel("x_values")
plt.ylabel("y_values")
plt.title("Graph between x and y values")
plt.plot(x, y)
plt.show()


"""
Example 3:
Draw a graph for y = sin(x) + cos(x).
"""

x = np.array([1, 2, 3, 4, 5])
y = np.sin(x) + np.cos(x)

plt.xlabel("x_values")
plt.ylabel("y_values")
plt.title("Graph between x and y values")
plt.plot(x, y)
plt.show()
