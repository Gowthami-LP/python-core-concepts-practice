employee = {
    "details": {
        "scores": (80, 90, 80, 95)
    }
}

# Count the number of times 80 appears
print(employee["details"]["scores"].count(80))

# Find the index of 95
print(employee["details"]["scores"].index(95))