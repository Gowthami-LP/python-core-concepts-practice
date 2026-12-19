text = "Hello Python"

table = str.maketrans("", "", "aeiou")

print(text.translate(table))  #Uses a translation table to replace or remove characters.