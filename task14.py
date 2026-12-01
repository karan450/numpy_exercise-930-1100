import numpy as np

arr = np.array([20,40,60,80,100])

normalization = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))

print(normalization)