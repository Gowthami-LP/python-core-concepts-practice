#----------------Convert Dictionary into JSON String-------------
import json

# Create a Python dictionary
employee = {
    "id": 101,
    "name": "Gowthami",
    "age": 27,
    "department": "Python Developer"
}

# Convert dictionary into JSON string
json_data = json.dumps(employee, indent=4, sort_keys=True) 
# use indent for pretty printing it creates 4 spaces 
# use sort_keys to sort the keys in ascending order
# Print the result
print(json_data)

# Check data type
print(type(json_data))