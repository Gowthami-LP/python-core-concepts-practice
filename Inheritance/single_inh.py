# Create a Student class
class Student:

    def __init__(self, name, marks):
        # Public attribute
        self.name = name

        # Private attribute
        self.__marks = marks

    # Method to display marks
    def get_marks(self):
        return self.__marks

    # Method to update marks safely
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated successfully")
        else:
            print("Marks must be between 0 and 100")


# Create a Student object
student1 = Student("Ravi", 85)

# Access the public attribute
print("Student name:", student1.name)

# Access marks through a method
print("Student marks:", student1.get_marks())

# Update marks using the setter method
student1.set_marks(95)

# Display updated marks
print("Updated marks:", student1.get_marks())

# Try to set invalid marks
student1.set_marks(150)