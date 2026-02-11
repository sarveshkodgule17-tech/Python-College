import pandas as pd


roll_series = pd.Series([1, 12, 3, 14], name='Roll')
name_series = pd.Series(['Ruturaj', 'Harshad', 'Niranjan', 'Atharv'], name='Name')
marks_series = pd.Series([85, 90, 78, 92], name='Marks')


data = {
    'Roll': roll_series,
    'Name': name_series,
    'Marks': marks_series
}


df = pd.DataFrame(data)

print("DataFrame:")
print(df)