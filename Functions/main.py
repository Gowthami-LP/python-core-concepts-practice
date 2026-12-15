class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def display_team(self):
        print(f"Team size: {self.team_size}")

manager = Manager("Ravi", 60000, 8)

manager.display_details()
manager.display_team()