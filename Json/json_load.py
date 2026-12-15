import json

# Open JSON file in read mode
with open("employee.json", "r") as file:

    # Read JSON file and convert into dictionary
    employee = json.load(file)

# Print complete employee data
print(employee)

# Access individual values
print("Employee Name:", employee["name"])
print("Employee Age:", employee["age"])
print("Employee Salary:", employee["salary"])

# Check data type
print(type(employee))