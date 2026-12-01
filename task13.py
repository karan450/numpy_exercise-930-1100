import numpy as np 

employees = np.array([ [101, 45000], [102, 65000], [103, 35000], [104, 80000], [105, 55000], [16, 90000], [107, 42000] ]) 

salaries = employees[:,1]
print(salaries)

average = np.mean(salaries)

above_average = salaries[salaries > average]

employees[:,1] = salaries + (salaries * 10/100)

print(employees)

print("-----highest salary ---- ")

highest_slry_index = np.argmax(employees[:,1])

print(employees[highest_slry_index])