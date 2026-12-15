makeup = ["Lipstick", "Kajal", "Foundation", "Mascara", "Blush"]

print(makeup)
print(type(makeup))

print("First item in the list:", makeup[0])
print("Last item in the list:", makeup[-1])

makeup.append("Eyeliner")
print("After Adding:", makeup)
print(type(makeup))

makeup.remove("Foundation")
print("After Removing:",makeup)
print(type(makeup))