import json
from pathlib import Path

employee = {
    "employee": {
        "name": "Gowthami",
        "department": "Python",
        "skills": ["Python", "SQL", "FastAPI"],
    }
}

json_file = Path(__file__).with_name("employee.json")

with json_file.open("w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)

with json_file.open("r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
print(data["employee"]["name"])
print(data["employee"]["skills"])
