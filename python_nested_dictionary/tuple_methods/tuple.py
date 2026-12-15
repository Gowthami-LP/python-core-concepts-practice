employee = {
    "details": {
        "scores": (80, 90, 95)
    }
}

scores = list(employee["details"]["scores"])

scores.append(100)

employee["details"]["scores"] = tuple(scores)

print(employee)