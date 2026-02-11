import pandas as pd


subjects = ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'English']
marks = [90, 85, 88, 92, 80]


marks_series = pd.Series(marks, index=subjects)

print("Custom Index Series:")
print(marks_series)