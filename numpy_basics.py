import numpy as np
# # 2D array — think of it as a table
# # 3 rows, 3 columns
# matrix = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])

# print(matrix.shape)      # (3, 3) — 3 rows, 3 columns
# print(matrix.ndim)       # 2 — it's 2-dimensional

# # Access single element — [row, column] — both start at 0
# print(matrix[0, 0])      # 1 — first row, first column
# print(matrix[1, 2])      # 6 — second row, third column

# # Access entire row
# print(matrix[0])         # [1 2 3] — first row

# # Access entire column
# print(matrix[:, 1])      # [2 5 8] — second column, all rows

# # Math still works on entire matrix at once
# print(matrix * 2)

# print(type(matrix.shape))
# print(type(matrix.ndim))

# arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

# Single element
# print(arr[0])   # 10
# print(arr[-1])  # 100

# # Slice — [start:stop] — stop is NOT included
# print(arr[2:5])     # [30, 40, 50]
# print(arr[:3])      # [10, 20, 30]
# print(arr[7:])      # [80, 90, 100]

# # 2D slicing — [rows, columns]
# matrix = np.array([
#     [1,  2,  3,  4],
#     [5,  6,  7,  8],
#     [9, 10, 11, 12]
# ])

# print(matrix[0, :])         # [1 2 3 4]
# print(matrix[:, 0])         # [1 5 9]
# print(matrix[0:2, 1:3])     # [[2 3][6 7]] 
# print("\n")
# print(matrix[2, :])         # [9 10 11 12]
# print("\n")
# print(matrix[:, 3])         # [[4 8 12]]
# print("\n")
# print(matrix[1:3, 0:2])     # [[5 6] [9 10]]

# matrix = np.array([
#     [10, 20, 30, 50],
#     [40, 50, 60, 70],
#     [70, 80, 90, 80],
#     [11, 22, 33, 44]
# ])

# print(matrix[3, :])             # [11, 22, 33, 44]
# print(matrix[:, 2])             # [30, 60, 90, 33]
# print(matrix[1:3, 2:4])         # [[60, 70] [90, 80]]
# print(matrix[-1, :])            # [11, 22, 33, 44]   
# print(matrix[:, -1])            # [50 70 80 44]

# data = np.array([10, 20, 30, 40, 50])

# print(np.sum(data))
# print(np.mean(data))
# print(np.max(data))
# print(np.min(data))
# print(np.std(data))

# # On 2D — axis=0 means column-wise, axis=1 means row-wise
# matrix = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])

# print(np.mean(matrix, axis=0))   # [4. 5. 6.] — mean of each column
# print(np.mean(matrix, axis=1))   # [2. 5. 8.] — mean of each row

# a = np.array([1, 2, 3])
# b = np.mean(a)

# print(a.dtype)   # int64  — whole numbers
# print(type(b))   # float64 — decimal

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
# print(arr.shape)

# # Reshape to 2D — 3 rows, 4 columns
# matrix = arr.reshape(3, 4)
# print(matrix)
# print(matrix.shape)

# # Reshape to 2D — 4 rows, 3 columns
# matrix2 = arr.reshape(4, 3)
# print(matrix2)
# print(matrix2.shape)

# # Shortcut — use -1 and NumPy calculates the other dimension for you
# matrix3 = arr.reshape(2, -1)
# print(matrix3)
# print(matrix3.shape)

# Random floats between 0 and 1
# print(np.random.rand(3, 3))

# Random integers — (low, high, size)
# print(np.random.randint(0, 100, (3,3)))

# Set seed — makes random numbers reproducible
# Same seed = same "random" numbers every time
# np.random.seed(42)
# print(np.random.rand(3))

my_arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
matrix = my_arr.reshape(2, -1)
print("Shape: ", matrix.shape)
print(matrix)

random_integers = np.random.randint(1, 51, (2,3))
print(random_integers)

np.random.seed(42)
print(np.random.rand(5))
