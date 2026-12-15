#            JUMPING STATEMENTS IN PYTHON
#==================================================
# break statement
#=================================================
for number in range(1, 11):

    # Stop the loop when number becomes 6
    if number == 6:
        break

    print(number)
    
#==================================================
# continue statement
#====================================================
for number in range(1, 6):

    # Skip number 3
    if number == 3:
        continue

    print(number)
    
#==================================================
# pass statement
#=======================================================

age = 20

if age >= 18:
    pass  # We will add the required code later
else:
    print("Minor")        