# 7. Conditional Replacement
# Given:
import numpy as np

scores = np.array([35, 80, 25, 90, 45, 60, 20, 75])
# Use np.where() to:

# Replace scores below 40 with 40.
print(np.where(scores<=40,40,scores))

# Classify scores as "Pass" or "Fail" using 40 as the passing 
# mark.
print(np.where(scores<40,"fail","pass"))
