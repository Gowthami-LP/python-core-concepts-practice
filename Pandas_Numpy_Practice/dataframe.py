import pandas as pd

data = {
    "Name": ["Gowthami", "Rahul", "Priya"],
    "Age": [27, 28, 25],
    "Salary": [45000, 50000, 40000]
}

df = pd.DataFrame(data)

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.describe())