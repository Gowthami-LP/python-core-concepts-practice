employee = {
    "employee": {
        "name": "gowthami",
        "department": "python developer",
        "email": "GOWTHAMI@GMAIL.COM"
    }
}

# Convert name to uppercase
employee["employee"]["name"] = employee["employee"]["name"].upper()

# Convert department to title case
employee["employee"]["department"] = employee["employee"]["department"].title()

# Convert email to lowercase
employee["employee"]["email"] = employee["employee"]["email"].lower()

print(employee)