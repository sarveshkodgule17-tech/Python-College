import numpy as np


one_d_array = np.array([1, 2, 3, 4, 5, 6])
print("Original one-dimensional array:")
print(one_d_array)


print("\nNumber of dimensions :", one_d_array.ndim)


print("Shape:", one_d_array.shape)


reshaped_array = one_d_array.reshape(2, 3)
print("\nReshaped array (2 rows, 3 columns):")
print(reshaped_array)

