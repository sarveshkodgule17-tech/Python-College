import numpy as np


arr = np.array([1, 2, 3, 4, 5])


value_to_check = int(input("Enter value:"))

# Use the 'in' operator to check if the value is present in the array
if value_to_check in arr:
    print(f"{value_to_check} is present in the array.")
else:
    print(f"{value_to_check} is not present in the array.")

