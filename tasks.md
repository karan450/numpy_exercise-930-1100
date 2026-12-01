11/26/26, 10:33 AM 

Markdown Live Preview 

# NumPy ~~-~~ Practical Exercises 

Instructions: Solve all 20 tasks using NumPy. Avoid Python loops wherever possible. Focus on array operations, indexing, filtering, mathematical functions and statistics. 

### 1. Array Creation 

Create a NumPy array containing numbers from 1 to 50. Display its shape, size, dimensions and data type 

## 2. Reshaping 

Create an array containing numbers from 1 to 24. Reshape it into a 4 x 6 matrix and then into a3 x 2 x 4 array. 

## 3. Indexing and Slicing 

Given: 

data ~~=~~ np.array([12, 25, 38, 45, 56, 67, 78, 89, 91, 100]) 

Extract: 

- First five elements. 

- Last three elements. 

- Every second element. 

- Elements from index 3 to 7. 

- Array in reverse order. 

### 4. Matrix Operations 

Create two 3 x 3 matrices and perform addition, subtraction, element ~~-w~~ ise multiplication and matrix multiplication. 

### 5. Statistical Analysis 

Given: 

marks ~~=~~ np.array([65, 78, 90, 55, 88, 92, 45, 76, 81, 69]) 

Calculate the mean, median, standard deviation, variance, minimum and maximum marks. 

## 6. Boolean Filtering 

Given: 

temperatures ~~=~~ np.array([22, 35, 18, 40, 29, 15, 38, 32, 25, 42]) 

Extract temperatures: 

- Above 30, 

* Below 20. * Between 25 and 40 (inclusive). 

https ~~:~~ //markdownliveprevie ~~w.~~ com 

116 

11/26/26, 10:33 AM 

Markdown Live Preview 

* Above 20 and below 35. 

S 

## 7. Conditional Replacement 

Given: 

scores ~~=~~ np.array([35, 88, 25, 90, 45, 62, 20, 75]) Use np.where() to’ * Replace scores below 40 with 40. * Classify scores as “pass" or “Fail” using 40 as the passing mark. 

### 8. Axis Operations 

Given: 

sales ~~=~~ np.array([ [1200, 1500, 1800], [9e0, 1100, 1300], [200@, 2200, 2500], [800, 1000, 1200] Dd 

Calculate: 

- Total sales of each row. 

- * Total sales of each column. * Average sales of each row. * Highest value in each column. 

## 9. Sorting and Unique Values 

Given: 

numbers ~~=~~ np.array([12, 45, 23, 12, 67, 45, 89, 23, 12, 90]) 

Perform: 

- Ascending sorting. 

- Descending sorting, 

- Extract unique values. 

- Count occurrences of each unique value. 

- Find the index of the maximum element. 

### 10. Broadcasting 

Given: 

https ~~:~~ //markdownliveprevie ~~w.~~ com 

216 

11/26/26, 10:33 AM 

Markdown Live Preview 

prices ~~=~~ np.array([ [10@, 200, 300], [400, 500, 620], (720, 800, 900] ) discount ~~=~~ np.array([10, 20, 30]) 

Subtract the corresponding discount from every row using broadcasting. 

### 11. Random Dataset Generation 

Generate: 

- 20 random integers between 1 and 100. 

- A4x 4 random matrix. 

- 50 random decimal values between 0 and 1 

Calculate the mean and maximum of each dataset. 

### 12. Missing Values 

Given: 

data ~~=~~ np.array([12, 2, np.nan, 40, np.nan, 62, 70, 80]) 

- Identify missing values. 

- * Count missing values. * Calculate the mean ignoring missing values. * Replace missing values with the mean. 

## 13. Employee Salary Analysis 

Given: 

employees ~~=~~ np.array([ [1e1, 45000], [1e2, 65000], (103, 35000], [1e4, seeee], [1e5, 55000], (16, 90000], (1e7, 42000] ) 

Columns: Employee ID, Salary. 

- « Extract all salaries. 

- Find average salary. 

- Display employees earning above average. 

- Increase every salary by 10%. 

- Find the employee with the highest salary. 

http ~~s~~ ://markdownliveprevie ~~w~~ .com 

3/6 

11/26/26, 10:33 AM 

Markdown Live Preview 

a 

#### 14. Normalization 

Given: 

data ~~<u>=</u>~~ np.array([2@, 40, 60, 80, 100]) Perform Min ~~-~~ Max normalization using: [ X ~~_{~~ normalized} ~~=~~ \frac{ ~~X-X_~~ {min}}( ~~X_~~ {max} ~~-~~ X ~~_{~~ min}} ] Display the original and normalized arrays. 

#### 15. Standardization 

Given: 

data ~~=~~ np.array([19, 20, 30, 40, 50, 62, 70]) 

Standardize the dataset using: [Z ~~=~~ \frac{ ~~X~~ -\mu}{\sigma}} 

Where: 

* (\mu) ~~=~~ Mean * (\sigma) ~~=~~ Standard deviation 

Verify the mean and standard deviation of the resulting array. 

## 16. Combining Arrays 

Create two arrays: 

a ~~=~~ np.array([10, 20, 36, 40]) b ~~=~~ np.array([50, 68, 76, 80]) 

Perform: 

* Horizontal stacking * Vertical stacking. * Concatenation. * Splitting the combined array into two equal parts. 

## 17. Student Performance Analysis 

Given: 

https ~~:~~ //markdownliveprevie ~~w.~~ com 

416 

11/26/26, 10:33 AM 

Markdown Live Preview 

marks ~~=~~ np.array([ [78, 85, 98], [65, 70, 80], [90, 95, 92], [45, 55, 60], [88, 82, 91] 

oD) 

Rows represent students and columns represent subjects. 

- Calculate total marks for each student. 

- Calculate average marks for each student. 

- Calculate average marks for each subject. 

- Find the student with the highest total marks. 

- Find students whose average is above 75. 

### 18. Mathematical Transformations 

Given: 

values ~~=~~ np.array([4, 9, 16, 25, 36, 49, 64]) 

Perform: 

- © Square root. 

- Square every element. 

- Multiply every element by 3. 

- Calculate the logarithm. 

- Round the results to two decimal places. 

### 19. Save and Load Dataset 

Create a5 x 5 NumPy array containing random integers. 

- Save it using np.save(). 

- * Load it using np.load() . 

- Display the loaded array. 

- Compare the original and loaded arrays using np.array ~~_e~~ qual() . 

## 20. Mini Machine Learning Data Preparation 

Given: 

dataset ~~=~~ np.array([ [20, see0ee, 2], [25, 60000, 3], [30, 75000, 4], [35, 90000, 5], [40, 100000, 6], [45, 120000, 7], [5e, 150000, 8], [55, 180000, 9] 

) 

https ~~:~~ //markdownliveprevie ~~w.~~ com 

5/6 

11/26/26, 10:33 AM 

Markdown Live Preview 

a 

Columns represent: 

Age | Salary | Years of Experience 

Perform the following: 

1. Extract Age, Salary and Experience into separate arrays. 

2. Calculate the mean of each feature. 

3. Calculate the standard deviation of each feature. 

4. Normalize all three features using Min ~~-~~ Max normalization. 

5. Standardize all three features using Z ~~-~~ score standardization. 

6. Reshape the normalized dataset into a suitable two ~~-d~~ imensional array. 

7. Generate a boolean mask for employees with more than 5 years of experience. 

8. Extract those employees. 

9. Verify that all normalized values fall between 0 and 1 

Expected outcome: Students should be comfortable with array, arange, reshape , indexing, slicing, mean, median, std, var, sum, max, min, where , boolean masking, broadcasting, sorting, unique, concatenate, stack, random, isnan, save, <u>load and basic normalization/standardization before starting machine learning.</u> 

http ~~s~~ ://markdownliveprevie ~~w~~ .com 

6/6 

