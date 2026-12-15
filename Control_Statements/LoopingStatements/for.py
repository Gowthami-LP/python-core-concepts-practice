#------------List-------------------
#students =["Gowthami", "Hari", "Priya", "Jayasurya"]
#------------String---------------
#students= "Gowthami, Hari"
#-----------Tuple------------------
#students =("Gowthami", "Hari", "Priya", "Jayasurya")
#-----------Set-------------------
#students ={"Gowthami", "Hari"}
#------------Dictionary---------
my_dict = {
    "name": "Gowthami",
    "age": 25,
    "city": "Hyderabad"
}

for key, value in my_dict.items():
    print(key, ":", value)