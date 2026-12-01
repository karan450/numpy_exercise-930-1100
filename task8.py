# 8. Axis Operations
# Given:
import numpy as np
sales = np.array([
    [1200, 1500, 1800],
    [900, 1100, 1300],
    [2000, 2200, 2500],
    [800, 1000, 1200]
])
# Calculate:

# Total sales of each row.
print(np.sum(sales, axis=1))

# Total sales of each column.

print(np.sum(sales, axis=0))

# Average sales of each row.

print(np.mean(sales, axis=1))

# Highest value in each column.

print(np.max(sales, axis=0))