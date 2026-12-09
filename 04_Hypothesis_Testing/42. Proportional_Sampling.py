
"""
Statistics Practice
Source notebook: 14. Hypothesis, KS test, Chi, Permutation, Proportional_sampling.ipynb

Topic: Proportional Sampling
"""

import numpy as np
import matplotlib.pyplot as plt


"""1. Proportional Sampling

Proportional Sampling is a sampling technique in which
the probability of selecting an element is proportional
to its corresponding value.

Example:

arr = [2.0, 6.0, 1.2, 5.8, 20.0]

The probability of selecting 20.0 is higher because
it has the maximum value.

The probability of selecting 1.2 is lower.

Why can't we select values randomly with equal probability?

If we use equal probability sampling, every element
has the same chance of being selected.

But in proportional sampling, each element should have
a probability proportional to its value.
"""


"""2. Proportional Sampling Procedure

Step 1: Calculate the sum of all elements.

S = d1 + d2 + d3 + ... + dn

Step 2: Normalize each element.

d1' = d1 / S

d2' = d2 / S

...

dn' = dn / S

Properties:

1. Every normalized value lies between 0 and 1.
2. The sum of all normalized values is 1.

Step 3: Calculate the cumulative sum.

C1 = d1'

C2 = d1' + d2'

C3 = d1' + d2' + d3'

...

Cn = 1

Step 4: Generate a random number.

r ~ Uniform(0, 1)

Step 5: Select an index based on the cumulative
probability intervals.
"""


"""3. Example of Proportional Sampling"""

arr = np.array([2.0, 6.0, 1.2, 5.8, 20.0])

n = len(arr)

total_sum = np.sum(arr)

print("Original Array:", arr)

print("Number of Elements:", n)

print("Sum:", total_sum)


"""4. Normalize Each Element"""

normalized_arr = arr / total_sum

print("Normalized Values:", normalized_arr)

print("Sum of Normalized Values:", np.sum(normalized_arr))


"""5. Calculate Cumulative Sum"""

cumulative_arr = np.cumsum(normalized_arr)

print("Cumulative Probabilities:", cumulative_arr)


"""6. Generate a Random Number"""

r = np.random.uniform(0, 1)

print("Random Number:", r)


"""7. Select an Index Using Cumulative Probabilities

If r <= C1:
    Select index 0

Elif r <= C2:
    Select index 1

Continue until the corresponding interval is found.

Example:

If r = 0.6, it lies between C3 and C4.

Therefore, index 3 is selected.

Python indexing starts from 0.
So index 3 represents the fourth element.
"""


def proportional_sampling(arr, n):

    arr = np.asarray(arr, dtype=float)

    if arr.ndim != 1:
        raise ValueError("Input array must be one-dimensional.")

    if len(arr) == 0:
        raise ValueError("Input array cannot be empty.")

    if np.any(arr < 0):
        raise ValueError("Array values cannot be negative.")

    if np.sum(arr) <= 0:
        raise ValueError("Sum of array values must be positive.")

    if n <= 0:
        raise ValueError("Number of samples must be positive.")

    normalized_arr = arr / np.sum(arr)

    cumulative_arr = np.cumsum(normalized_arr)

    random_values = np.random.uniform(0, 1, n)

    selected_indices = np.searchsorted(
        cumulative_arr,
        random_values,
        side="left"
    )

    return selected_indices


"""8. Perform Proportional Sampling"""

arr = np.array([2.0, 6.0, 1.2, 5.8, 20.0])

selected_indices = proportional_sampling(arr, 10)

print("Selected Indices:", selected_indices)

selected_values = arr[selected_indices]

print("Selected Values:", selected_values)


"""9. Select Only One Element"""

arr = np.array([2.0, 6.0, 1.2, 5.8, 20.0])

selected_index = proportional_sampling(arr, 1)[0]

selected_value = arr[selected_index]

print("Selected Index:", selected_index)

print("Selected Value:", selected_value)


"""10. Repeat Sampling to Understand Probability

We can repeat the sampling process many times
to observe how frequently each element is selected.

Elements with higher values should generally
be selected more frequently.
"""


arr = np.array([2.0, 6.0, 1.2, 5.8, 20.0])

no_of_samples = 10000

selected_indices = proportional_sampling(
    arr,
    no_of_samples
)

selection_counts = np.bincount(
    selected_indices,
    minlength=len(arr)
)

observed_probabilities = selection_counts / no_of_samples

expected_probabilities = arr / np.sum(arr)

print("Original Values:", arr)

print("Expected Probabilities:", expected_probabilities)

print("Observed Probabilities:", observed_probabilities)


"""11. Visualize Expected and Observed Probabilities"""

indices = np.arange(len(arr))

width = 0.35

plt.bar(
    indices - width / 2,
    expected_probabilities,
    width,
    label="Expected Probability"
)

plt.bar(
    indices + width / 2,
    observed_probabilities,
    width,
    label="Observed Probability"
)

plt.xlabel("Array Index")

plt.ylabel("Probability")

plt.title("Proportional Sampling")

plt.xticks(indices)

plt.legend()

plt.show()


"""12. Important Points

1. Proportional sampling assigns probabilities according
   to the values of the elements.

2. Normalization converts values into probabilities.

3. The sum of normalized probabilities is 1.

4. Cumulative sum helps identify the selected interval.

5. np.random.uniform(0, 1) generates a random number.

6. np.searchsorted() finds the selected index.

7. This implementation samples with replacement.
   The same index can be selected multiple times.

8. Negative values are not allowed because they cannot
   represent valid sampling probabilities.
"""
