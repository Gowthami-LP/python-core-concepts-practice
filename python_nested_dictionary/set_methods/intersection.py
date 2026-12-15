employee = {
    "completed": {"Python", "SQL", "Docker"},
    "required": {"Python", "SQL", "FastAPI"}
}

result = employee["completed"].intersection(employee["required"])

print(result)