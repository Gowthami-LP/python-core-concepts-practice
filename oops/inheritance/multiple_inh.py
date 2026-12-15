# First parent class
class Father:
    def father_property(self):              # Father class method
        print("Father owns a house")

# Second parent class
class Mother:

    def mother_property(self):              # Mother class method
        print("Mother owns a car")
# Child class inherits from both parents
class Child(Father, Mother):

    def child_details(self):                # Child class method
        print("This is the child class")
# Creating child class object
child = Child()
child.father_property()                     # Calling Father class method
child.mother_property()                     # Calling Mother class method
child.child_details()                       # Calling Child class method