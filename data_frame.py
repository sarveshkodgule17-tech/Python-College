import pandas as pd


data = [
    [1, "Ruturaj"],
    [3, "Niranjan"],
    [13, "Vikrant"],
    [14, "Atharv"]
]

# Create the DataFrame and specify column names
df = pd.DataFrame(data, columns=["roll", "name"])

print("DataFrame:")
print(df)