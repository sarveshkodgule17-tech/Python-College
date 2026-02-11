import pandas as pd


subjects = ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'English']
marks = [90, 85, 88, 92, 80]


marks_series = pd.Series(marks, index=subjects)
print("Original Series:")
print(marks_series)


sorted_series = marks_series.sort_values(ascending=True)
print("\nSeries Sorted in Ascending Order:")
print(sorted_series)