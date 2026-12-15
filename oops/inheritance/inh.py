class Employee:       # Parent class
    # Initialize employee details
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
    # Display employee details
    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
# Developer inherits from Employee
class Developer(Employee):
    # Developer-specific method
    def write_code(self):
        print(self.name, "is writing Python code")
# Tester inherits from Employee
class Tester(Employee):
    # Tester-specific method
    def test_application(self):
        print(self.name, "is testing the application")
# Creating Developer object
developer = Developer("Gowthami", 101)
# Creating Tester object
tester = Tester("Rahul", 102)
# Calling Developer methods
developer.display_details()
developer.write_code()
# Calling Tester methods
tester.display_details()
tester.test_application()