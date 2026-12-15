college ={
    
    "name": "Vijayam Science and Arts Degree College",
    "location": "Chittoor, Andhra Pradesh",
    "affiliated_to": "Sri Venkateswara University",
    "established_year": 2003,
    "college_type": "Private",
    "website": "www.vijayam.edu.in"
}
print("College details:", college)
print(type(college))

print("College Name:", college["name"])
print("Location:", college["location"])

college["state"] = "Andhra Pradesh"
print("After adding:", college)

college["website"] = "https://vijayam.edu.in"
print("After updating:", college)

del college["college_type"]
print("After deleting:", college)