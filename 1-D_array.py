
import numpy as np

# Creating a 1D array
a = np.array([10, 30, 40.5, 50, 100])
print("Array:", a)

# Using linspace()
b = np.linspace(1, 10, 6)
print("Linspace:", b)

# Using arange()
c = np.arange(10)
print("Arange:", c)

d = np.arange(1, 10)
print("Arange with start:", d)

e = np.arange(10, 1, -1)
print("Arange with step:", e)

# Using zeros() and ones()
f = np.zeros(5)
print("Zeros:", f)

g = np.ones(5)
print("Ones:", g)

# Indexing
print("First element:", a[0])
print("Third element:", a[2])

# Slicing
print("First three elements:", a[0:3])
print("Elements from index 2:", a[2:])
print("First two elements:", a[:2])

# Arithmetic operations
print("Addition:", a + 5)
print("Multiplication:", a * 2)

# Sorting
print("Sorted array:", np.sort(a))
