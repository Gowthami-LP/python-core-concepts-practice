is_logged_in = True
balance = 50000
product_price = 30000

if is_logged_in:
    print("User logged in successfully")

    if balance >= product_price:
        print("Payment successful")
        print("Order placed")
    else:
        print("Insufficient balance")

else:
    print("Please login first")