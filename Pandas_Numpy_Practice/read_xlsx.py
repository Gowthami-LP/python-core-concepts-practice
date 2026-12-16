import pandas as pd

#df = pd.read_excel("employee.xlsx")
#-------------To read a specific worksheet-------
df = pd.read_excel("employee.xlsx", sheet_name="Employees")


print(df)

print(df)