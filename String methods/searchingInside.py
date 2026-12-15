text = "Python,Java,SQL"

languages = text.split(",")
# splits the string into a list

print(languages)

languages = ["Python", "Java", "SQL"]

result = ", ".join(languages)
# joins the list elements into a string 
print(result)