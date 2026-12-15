employee = {"name": "Gowthami", "age": 25}
print(employee)

employee.update({"age": 26, "city": "Bengaluru"}) 
# updates the value of the key "age" and add city
print(employee)
result = employee.setdefault("department", "IT") 
# returns the value of the key "department" if it exists, otherwise adds the key with the default value

print(result)
print(employee)

keys = ["name", "age", "city"]

employee = dict.fromkeys(keys, None) 
# creates a new dictionary with the specified keys and sets their values to None

print(employee)