text = "hello"

table = str.maketrans("helo", "HELO") #Creates a translation table for character replacement.

print(text.translate(table))