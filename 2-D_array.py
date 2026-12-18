
import numpy as np

# Creating a 2D array
A = np.array([[2, 4, 6],
              [5, 3, 2]])

print("First Array:")
print(A)

# Finding dimensions
print("Number of dimensions:", A.ndim)

# Finding size
print("Size of array:", A.size)

# Finding shape
print("Shape of array:", A.shape)

# Creating another 2D array
B = np.array([[1, 2, 3],
              [4, 5, 6]])

print("Second Array:")
print(B)

# Addition
print("Addition:")
print(A + B)

# Subtraction
print("Subtraction:")
print(A - B)

# Element-wise multiplication
print("Element-wise Multiplication:")
print(A * B)

# Transpose
print("Transpose:")
print(A.T)

# Matrix multiplication using @
C = np.array([[1, 2],
              [3, 4]])

D = np.array([[5, 6],
              [7, 8]])

print("Matrix C:")
print(C)

print("Matrix D:")
print(D)

print("Matrix Multiplication using @:")
print(C @ D)
