numbers = {10, 20, 30}

numbers.add(40) # adds 40 to the set
print(numbers)

numbers.update([50, 60]) # adds multiple values to the set
print(numbers)

numbers.discard(100)  # No error if missing 
numbers.remove(10)    # Removes 10
print(numbers)