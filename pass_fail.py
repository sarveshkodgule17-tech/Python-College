import pandas as pd
import numpy as np


data = {
    'Roll': [1,12,13,14],
    'Name': ['ruturaj', 'harshad', 'vikrant', 'atharv'],
    'Marks': [85, 90, 78, 92]
}

df = pd.DataFrame(data)


df['Grade'] = np.where(df['Marks'] >= 40, 'Pass', 'Fail')

print("DataFrame with Grades:")
print(df)