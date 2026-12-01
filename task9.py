# 9. Sorting and Unique Values
# Given:
import numpy as np

numbers = np.array([12, 45, 23, 12, 67, 45, 89, 23, 12, 90])
# Perform:

# Ascending sorting.
# print(np.sort(numbers))
# Descending sorting.
# print(np.sort(numbers)[::-1])
# Extract unique values.
values,counts = np.unique(numbers,return_counts=True)
only_once = values[counts==1]
print(only_once)

# Count occurrences of each unique value.


# Find the index of the maximum element.

print(np.argmax(numbers))