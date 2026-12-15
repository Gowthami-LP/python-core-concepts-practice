
#     CONDITIONAL STATEMENTS IN PYTHON
#==================================================
# if statement
#==================================================

age=20 # Check whether age is greater than or equal to 18
if age>=18:
    print("You are eligible to vote")
    
#==================================================
#  if-else ststement
#==================================================

age = 16

# Check whether the person is eligible to vote
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")
    
#==================================================
# if-elif-else statement
#==================================================

marks=85 # Check the marks and assign a grade
if marks>=90:
    print("Grade A+")
elif marks>=80:
    print("Grade A")
elif marks>=70:
    print("Grade B")
elif marks>=60:
    print("Grade C")
else: 
    print("Fail")
#==================================================
# Nested if ststement
#==================================================

age=25
has_id=True 
# First check the age
if age>=18:
    # If age is valid, check whether the person has an ID
    if has_id:
        print("Entry allowed")    
#==================================================
# Nested if-else statement
#==================================================
age = 20
has_id = False

# First check the age
if age >= 18:

    # Now check whether the person has an ID
    if has_id:
        print("Entry allowed")
    else:
        print("ID is required")
else:
    print("You are under 18")
#==================================================
# Short-Hand if
#==================================================
age=20 
if age>=18: print("Adult")

#==================================================
# Short-Hand if-else
#==================================================
age = 20

# Choose the message based on age
message = "Adult" if age >= 18 else "Minor"

print(message)
             