import json

# JSON string
json_data = '''
{
    "id": 101,
    "name": "Gowthami",
    "age": 27,
    "department": "Python Developer"
}
'''

# Convert JSON string into Python dictionary
employee = json.loads(json_data)

# Print dictionary
print(employee)

# Access individual values
print(employee["name"])
print(employee["age"])

# Check data type
print(type(employee))