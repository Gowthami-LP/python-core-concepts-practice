data = {
    "name": "Gowthami",
    "age": 25
}

message = "My name is {name} and my age is {age}".format_map(data) #Formats a string using a dictionary.

print(message)