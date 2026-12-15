
# Import csv module to create CSV files
import csv

# Import Workbook to create Excel files
from openpyxl import Workbook

# Import PDF-related classes from reportlab
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle

# Import colors for PDF table formatting
from reportlab.lib import colors


# STEP 1: Create a single dictionary with 10 student profiles

students = {

    1: {"name": "Likitha", "age": 26, "gender": "Female", "course": "Python"},
    2: {"name": "Priya", "age": 23, "gender": "Female", "course": "Java"},
    3: {"name": "Jayasurya", "age": 29, "gender": "Male", "course": "Django"},
    4: {"name": "Jyothi", "age": 24, "gender": "Female", "course": "Python"},
    5: {"name": "Hari", "age": 27, "gender": "Male", "course": "SQL"},
    6: {"name": "Gowthami", "age": 23, "gender": "Female", "course": "Java"},
    7: {"name": "Chaithu", "age": 25, "gender": "Male", "course": "FastAPI"},
    8: {"name": "Theju", "age": 21, "gender": "Female", "course": "Python"},
    9: {"name": "Dhanush", "age": 24, "gender": "Male", "course": "Django"},
    10: {"name": "Deepu", "age": 22, "gender": "Female", "course": "SQL"}

}


# STEP 2: Convert the nested dictionary into a list of dictionaries

student_records = []

# Loop through every student in the main dictionary
for student_id, details in students.items():

    # Create a new dictionary for each student
    record = {
        "Student ID": student_id,
        "Name": details["name"],
        "Age": details["age"],
        "Gender": details["gender"],
        "Course": details["course"]
    }

    # Add the student dictionary to the list
    student_records.append(record)


# STEP 3: Create an Excel file

def create_excel():

    # Create a new Excel workbook
    workbook = Workbook()

    # Select the active worksheet
    sheet = workbook.active

    # Give a name to the worksheet
    sheet.title = "Student Details"

    # Create column headings
    headers = ["Student ID", "Name", "Age", "Gender", "Course"]

    # Insert headings into the first row
    sheet.append(headers)

    # Loop through all student records
    for student in student_records:

        # Insert student details as a new Excel row
        sheet.append(list(student.values()))

    # Save the Excel file
    workbook.save("students.xlsx")

    # Display success message
    print("Excel file created successfully!")


# STEP 4: Create a CSV file

def create_csv():

    # Open a new CSV file in write mode
    with open("students.csv", "w", newline="", encoding="utf-8") as file:

        # Define the CSV column headings
        headers = ["Student ID", "Name", "Age", "Gender", "Course"]

        # Create a CSV writer using dictionary keys as headings
        writer = csv.DictWriter(file, fieldnames=headers)

        # Write the column headings into the CSV file
        writer.writeheader()

        # Write all student records into the CSV file
        writer.writerows(student_records)

    # Display success message
    print("CSV file created successfully!")


# STEP 5: Create a PDF file

def create_pdf():

    # Create a new PDF document
    pdf = SimpleDocTemplate("students.pdf")

    # Create a list to store PDF table data
    data = []

    # Add column headings to the PDF table
    data.append(["Student ID", "Name", "Age", "Gender", "Course"])

    # Loop through all student records
    for student in student_records:

        # Add each student as a new PDF table row
        data.append(list(student.values()))

    # Create a table using the student data
    table = Table(data)

    # Apply formatting to the PDF table
    style = TableStyle([

        # Set heading background color
        ("BACKGROUND", (0, 0), (-1, 0), colors.blue),

        # Set heading text color
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        # Align all table content to the center
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),

        # Add borders to all cells
        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        # Add padding inside cells
        ("PADDING", (0, 0), (-1, -1), 8),

    ])

    # Apply the formatting to the table
    table.setStyle(style)

    # Build and save the PDF document
    pdf.build([table])

    # Display success message
    print("PDF file created successfully!")


# STEP 6: Execute all three functions

# Generate the Excel file
create_excel()

# Generate the CSV file
create_csv()

# Generate the PDF file
create_pdf()

# Display final completion message
print("All three student reports generated successfully!")
