employee = {"name": "Gowthami", "age": 25}
print(employee)
employee.clear()
# removes all the keys and values from the dictionary
print(employee)

original = {"name": "Gowthami", "age": 25}

duplicate = original.copy() # creates a copy of the original dictionary
duplicate["age"] = 26

print(original)
print(duplicate)