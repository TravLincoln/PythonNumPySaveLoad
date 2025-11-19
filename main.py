import numpy as np

# Save a NumPy array
'''
array = np.array([[1, 2, 3], [4, 5, 6]])

np.save("data", array)
print("NumPy array successfully saved.")
'''

# Load a NumPy array
'''
array = np.load("data.npy")
print(array)
'''


# Save multiple NumPy arrays
'''
array1 = np.array([[1, 2, 3], [4, 5, 6]])
array2 = np.array([[1.1, 2.2, 3.3, 4.4]])
array3 = np.array([2025, 2026, 2027, 2028])

# savez()= z means zipped, used to save multiple NumPy arrays all within the same file
#np.savez("data", array1, array2, array3)

# if you have a lot of data to work with, you can save data as a compressed file
# uses less memory but slower to load and work with
# best when sharing online
np.savez_compressed("data2", array1, array2, array3)
print("NumPy arrays successfully saved.")
'''


# Load multiple NumPy array
arrays = np.load("data.npz")

array1 = arrays["arr_0"]
array2 = arrays["arr_1"]
array3 = arrays["arr_2"]

print(array3)