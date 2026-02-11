import pandas as pd


subjects = ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'English']
marks = [90, 85, 88, 92, 80]


marks_series = pd.Series(marks, index=subjects)


mean_marks = marks_series.mean()


sum_marks = marks_series.sum()

print("Mean of Marks:", mean_marks)
print("Sum of Marks:", sum_marks)
