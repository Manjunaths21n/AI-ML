"""A first tour of NumPy fundamentals.

Install once with: python -m pip install numpy
Run this file with: python Fundamental.py
Read each section, change the examples, and run it again to experiment.
"""

import numpy as np


def section(title):
    print(f"\n=== {title} ===")


def main():
    # 1. Creating arrays
    section("1. Creating arrays")
    python_list = [1, 2, 3, 4]
    arr = np.array(python_list)
    print("From a list:", arr)

    # Array creation methods from NumPy
    print("Zeros:", np.zeros(3))
    print("Ones (2x3):\n", np.ones((2, 3)))
    print("arange(0, 10, 2):", np.arange(0, 10, 2))   # start, stop (excluded), step
    print("linspace(0, 1, 5):", np.linspace(0, 1, 5))  # 5 evenly spaced points
    print("Identity matrix:\n", np.eye(3))

    # 2. Array attributes
    section("2. Array attributes")
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    print(matrix)
    print("shape:", matrix.shape)   # (rows, columns)
    print("ndim:", matrix.ndim)     # number of dimensions
    print("size:", matrix.size)     # total number of elements
    print("dtype:", matrix.dtype)   # data type of the elements

    # 3. Vectorized math: operations apply to every element, no loop needed
    section("3. Vectorized math")
    a = np.array([1, 2, 3])
    b = np.array([10, 20, 30])
    print("a + b =", a + b)
    print("a * b =", a * b)
    print("a ** 2 =", a ** 2)
    print("sqrt(a) =", np.sqrt(a))
    print("Python list * 2:", [1, 2, 3] * 2, " vs  NumPy array * 2:", a * 2)

    # 4. Indexing and slicing
    section("4. Indexing and slicing")
    nums = np.arange(10)
    print("nums:", nums)
    print("nums[0]:", nums[0], "| nums[-1]:", nums[-1])
    print("nums[2:5]:", nums[2:5])
    print("nums[::2]:", nums[::2])
    print("matrix[1, 2]:", matrix[1, 2])     # row 1, column 2
    print("First row:", matrix[0])
    print("Second column:", matrix[:, 1])

    # 5. Boolean masks: select elements that meet a condition
    section("5. Boolean masks")
    print("nums > 5:", nums > 5)
    print("Values > 5:", nums[nums > 5])
    print("Even values:", nums[nums % 2 == 0])

    # 6. Reshaping
    section("6. Reshaping")
    flat = np.arange(12)
    grid = flat.reshape(3, 4)
    print("arange 12:\n", flat)
    print("Reshaped to 3x4:\n", grid)
    print("Transposed (4x3):\n", grid.T)
    print("Flattened back:", grid.flatten())

    # 7. Aggregations and the axis argument
    section("7. Aggregations")
    print("Sum of all:", grid.sum())
    print("Mean:", grid.mean(), "| Min:", grid.min(), "| Max:", grid.max())
    print("Standard deviation:", round(grid.std(), 3))
    print("Sum of each column (axis=0):", grid.sum(axis=0))
    print("Sum of each row (axis=1):", grid.sum(axis=1))

    # 8. Broadcasting: NumPy stretches smaller arrays to match shapes
    section("8. Broadcasting")
    row = np.array([100, 200, 300, 400])
    print("grid + row:\n", grid + row)  # row is added to every row of grid

    # 9. Matrix multiplication
    section("9. Matrix multiplication")
    m1 = np.array([[1, 2], [3, 4]])
    m2 = np.array([[5, 6], [7, 8]])
    print("Element-wise m1 * m2:\n", m1 * m2)
    print("Matrix product m1 @ m2:\n", m1 @ m2)

    # 10. Random numbers (useful for ML)
    section("10. Random numbers")
    rng = np.random.default_rng(seed=42)  # a seed makes results repeatable
    print("Random integers:", rng.integers(1, 100, size=5))
    print("Random normal values:", rng.normal(loc=0, scale=1, size=3).round(3))

    # 11. Copies vs views
    section("11. Copies vs views")
    original = np.array([1, 2, 3, 4])
    view = original[:2]          # slicing creates a view, not a copy
    view[0] = 99
    print("After changing the view, original is:", original)
    safe_copy = original.copy()
    safe_copy[1] = -1
    print("After changing the copy, original is:", original)


if __name__ == "__main__":
    main()


# Practice ideas:
# 1. Create a 5x5 array of numbers from 1 to 25 and print its diagonal (np.diag).
# 2. From np.arange(20), select only values divisible by 3.
# 3. Create a 4x3 array of random integers and find the max of each column.
# 4. Normalize an array so its values range from 0 to 1:
#    (arr - arr.min()) / (arr.max() - arr.min())
# 5. Multiply a 2x3 matrix by a 3x2 matrix using @ and check the result's shape.
