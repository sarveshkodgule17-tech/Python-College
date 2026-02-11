import numpy as np


data = np.array([3, 1, 2, 1, 4, 1, 2, 3, 1,5])

# Step 2: Apply np.bincount() to count the occurrences of each element.
# This returns an array where the value at each index corresponds to the frequency
# of that index in the original array.
# 0 comes 0 times,1 comes 4 times,2 comes 2 times,....
counts = np.bincount(data)
print("Counts of each element:", counts)

# Step 3: Use np.argmax() to get the index of the maximum count.
# That index corresponds to the most frequent element.
most_frequent = np.argmax(counts)
print("Most frequent value in the array:", most_frequent)
