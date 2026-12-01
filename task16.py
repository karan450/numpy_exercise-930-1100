import numpy as np
a = np.array([10, 20, 36, 40]) 
b = np.array([50, 68, 76, 80]) 

combined = np.vstack((a,b))

combined_with_concate = np.concatenate((a,b), axis=1)

print(combined_with_concate)