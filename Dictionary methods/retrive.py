employee = {
    "name": "Gowthami",
    "age": 25
}

print(employee.get("name")) # returns the value of the key "name"
print(employee.get("salary")) # returns None if the key is not found
print(employee.get("salary", 30000)) # returns the default value if the key is not found


print(employee.keys())# returns all keys in the dictionary

print(employee.values()) # returns all values in the dictionary

print(employee.items()) # returns all keys and values in the dictionary

