#------------List Comprehension with integers----------------
numbers=[1,2,3,4,5]
squares=[number * number for number in numbers]
print(squares)
#--------------List Comprehension with Strings----------------
names=["gowthami","jayasurya", "jyothi", "purushotham"]
uppercase_names=[name.upper() for name in names]
print(uppercase_names)
#-------------List Comprehension for fiinding length of strings---------------
length=[len(name) for name in names]
print(length)
#-------------List Comprehension with if condition---------------
even_numbers=[number for number in numbers if number % 2 == 0]
print(even_numbers)
odd_numbers=[number for number in numbers if number % 2!=0]
print(odd_numbers)
result=[number for number in numbers if number >3]
print(result)
#-------------List Comprehension with if-else condition----------
result1=["Even" if number %2 ==0 else "odd" for number in numbers]
print(result1)