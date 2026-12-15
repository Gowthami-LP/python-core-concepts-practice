from openpyxl import load_workbook
# Open Excel workbook
workbook = load_workbook("employee.xlsx")

# Select active sheet
sheet = workbook.active

# Create empty nested dictionary
employees = {}

# Read Excel rows
for row in range(2, sheet.max_row + 1):

    emp_id = sheet.cell(row, 1).value

    name = sheet.cell(row, 2).value

    department = sheet.cell(row, 3).value

    salary = sheet.cell(row, 4).value

    # Store employee information
    employees[emp_id] = {
        "name": name,
        "department": department,
        "salary": salary
    }
# Display nested dictionary
print(employees)