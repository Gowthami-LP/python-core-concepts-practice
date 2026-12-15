import json

# Create employee dictionary
employee = {
    "id": 101,
    "name": "Gowthami",
    "age": 27,
    "department": "Python Developer",
    "salary": 50000
}

# Open a JSON file in write mode
with open("employee.json", "w") as file:

    # Write dictionary data into JSON file
    json.dump(employee, file, indent=4)

print("Employee data saved successfully!")