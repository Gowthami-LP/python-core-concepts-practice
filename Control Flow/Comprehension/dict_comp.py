#---------Dictionary Comprehension with integers---------------
numbers=[1,2,3,4,5]
squares={number: number *2 for number in numbers}
print(squares)
#--------Dictionary Comprehesion with Strings--------
names=["Ravi", "Babu","Hari"]
name_length={name:len(name) for name in names}
print(name_length)
#---------Dictionary Comprehension with if condition--------
even_numbers={number:number *2 for number in numbers if number %2==0}
print(even_numbers)
#--------for two lists------------
names1=["Gowthami", "Jayasurya","Jyothi"]
ages=[25,29,45]
name_age={name: age for name,  age in zip(names1, ages)} 
#zip() combines corresponding elements.
print(name_age)