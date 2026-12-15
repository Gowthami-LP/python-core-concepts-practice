employee = {
    "details": {
        "name": "Gowthami"
    }
}

employee["details"].setdefault("department", "Python")

print(employee)

employee["details"].clear()

print(employee)