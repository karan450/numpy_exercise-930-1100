import numpy as np
data = np.array([12, 2, np.nan, 40, np.nan, 62, 70, 80])

missing_values = np.isnan(data)
print(np.count_nonzero(missing_values))
mean = np.nanmean(data)
newarr = np.where(missing_values,mean,data)
print(newarr)