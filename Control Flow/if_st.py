#--------if-------------
# Store a number
number = 10

# Check whether the number is greater than 0
if number > 0:
    #  executes only if the condition is True
    print("The number is positive")
#---------- if-else----------  
if number % 2 == 0:# % gives remainder
# If remainder is 0, the number is even
    print("The number is even")
else:
    # executes when the if condition is False
    print("Odd number")
#--------if-elif-else----------
    # Check whether the number is positive
if number > 10:
    print("Positive")
# Check whether the number is negative
elif number < 10:
    print("Negative")

# If both conditions are false, the number must be zero
else:
    print("Zero")