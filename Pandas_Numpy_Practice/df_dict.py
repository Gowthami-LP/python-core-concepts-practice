import pandas as pd

employees = [
    {"ID": 101, "Name": "Gowthami", "Salary": 45000},
    {"ID": 102, "Name": "Rahul", "Salary": 50000},
    {"ID": 103, "Name": "Priya", "Salary": 40000}
]

df = pd.DataFrame(employees)

print(df)