python_students = {"Ravi", "Vani", "Gowthami"}
java_students = {"Vani", "Rahul", "Gowthami"}
print(python_students.union(java_students))
# returns all unique elements from both sets

print(python_students.intersection(java_students))
#returns common elements from both sets

print(python_students.difference(java_students))
# returns elements present in python-students but not in java_students

print(python_students.symmetric_difference(java_students))
# returns elements present in either of the sets but not in both
