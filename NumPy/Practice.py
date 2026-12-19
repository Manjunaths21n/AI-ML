#array creation
import numpy as np

# create an array from a list
lst = [1, 2, 3, 4]
arr = np.array(lst)
# marr = np.ones((4, 4), dtype=int)  # create a 4x4 matrix of ones with integer type
marr = np.arange(16).reshape((4, 4))  # create a 4x4 matrix with values from 0 to 15
print("Array from list:", arr)
print("Reshaped 4x4 matrix:\n", marr)

# Methods
# print("Zeros:", np.zeros(3))
# print("Ones (2x3):\n", np.ones((2, 3)))
# print("arange(0, 10, 2):", np.arange(0, 10, 2))
# print("linspace(0, 1, 5):", np.linspace(0, 1, 5))
# print("Identity matrix:\n", np.eye(3))

# arr[1:3] = 9
# print("Slice arr[1:3]:", arr)
# lst[1:3] = 9
# print("Modified list:", lst) # Error: can't assign a single value to a slice of a list in this way

# print("Fancy indexing arr[[0,2]]:", arr[[0,2]])
print("Fancy indexing multi D array:", marr[1, 2])