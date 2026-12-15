# Grandparent class
class Grandfather:
    def grandfather_property(self):         # Grandfather class method
        print("Grandfather owns a house")
# Parent class inherits Grandfather
class Father(Grandfather):
    def father_property(self):              # Father class method
        print("Father owns a car")
# Child class inherits Father
class Child(Father):
    def child_details(self):                # Child class method
        print("This is the child class")
# Creating child class object
child = Child()
child.grandfather_property()                # Calling Grandfather method
child.father_property()                     # Calling Father method
child.child_details()                       # Calling Child method