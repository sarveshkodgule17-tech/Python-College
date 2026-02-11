import numpy as np

array_3x3 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])


print("Original 3x3 Array:")
print(array_3x3)


print("\nNumber of Dimensions :", array_3x3.ndim)


print("Shape:", array_3x3.shape)



# 1. Extract the first two rows, and the first two columns
slice_top_left = array_3x3[:2, :2]
print("\nSliced Array (First two rows and first two columns):")
print(slice_top_left)

# 2. Extract the second row
second_row = array_3x3[1, :]
print("\nSecond Row:")
print(second_row)

# 3. Extract the third column
third_column = array_3x3[:, 2]
print("\nThird Column:")
print(third_column)