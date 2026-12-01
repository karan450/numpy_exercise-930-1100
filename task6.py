# 6. Boolean Filtering
# Given:
import numpy as np
temperatures = np.array([22, 35, 18, 40, 29, 15, 38, 32, 25, 42])
# Extract temperatures:

# Above 30.
# Below 20.
# Between 25 and 40 (inclusive).
# Above 20 and below 35.

print(temperatures[temperatures > 30])
print(temperatures[temperatures < 20])
print(temperatures[(temperatures >= 25) & (temperatures <= 40)])
