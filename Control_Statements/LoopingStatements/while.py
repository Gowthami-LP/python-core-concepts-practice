correct_pin= 1234
pin =0

while pin != correct_pin:
    pin = int(input("Enter your PIN:"))
    
    if pin == correct_pin:
        print("Access granted")
    else:
        print("Access denied. Try again.")