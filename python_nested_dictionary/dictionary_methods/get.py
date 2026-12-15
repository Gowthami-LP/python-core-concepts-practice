employee = {
    "details": {
        "name": "Gowthami",
        "age": 27
    }
}

print(employee["details"].get("name"))

print(employee["details"].keys()) #keys() method returns a view object that displays in list

print(employee["details"].values())# valuees() method returns a view object that displayes in list

print(employee["details"].items())# items() method returns present in the employee dictionary

employee["details"].pop("age") # pop()

print(employee)