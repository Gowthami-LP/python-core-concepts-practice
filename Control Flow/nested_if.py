# Store username and password
username = "admin"
password = "1234"

# First check whether the username is correct
if username == "admin":

    # This if is inside the first if
    # Check whether the password is correct
    if password == "1234":
        print("Login successful")
    else:
        print("Incorrect password")

else:
    print("Incorrect username")