#----------positional arguments----------
def student_details(name, course):    # name, age are parameters
    print("Name:", name)
    print("Course:", course)


# student_details("Gowthami", "Devops")  # argument values are passed according to the positions

#----------------Keyword arguments------------

student_details(course="Devops", name="Gowthami") # argument values are passed using parameter names

#----------Default argument-------
def greet(name="Guest"):
    print("Welcome", name)


greet()           # default argument
greet("Gowthami")

#------------variable length positional argument (*args)---------
def calculate_total(*numbers):         # using * args for multiple postional arguments
    total = 0

    for number in numbers:
        total += number

    return total


print(calculate_total(10, 20))
print(calculate_total(10, 20, 30, 40))   # multiple positional arguments

#------------variable length keyword arguments----------

def employee_details(**details):  # using *kwargs for for multiple keyword arguments

    for key, value in details.items():
        print(key, ":", value)


employee_details(   #passing multiple keyword arguments
    name="Gowthami",
    department="IT",
    salary=50000
)