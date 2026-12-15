class Employee:   # Employee is a class name

    def display(self):
        print("Employee details")


# Creating an object
employee1 = Employee()  #employee1 is an object name

# Calling method
employee1.display()

#-----------__init()__-----------


class Employee:

    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)


employee1 = Employee("Gowthami", 25, "IT")

employee1.display()


#------------Attributes and methods---------------
class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Balance:", self.balance)


account1 = BankAccount("Gowthami", 10000)

account1.deposit(5000)

account1.display_balance()