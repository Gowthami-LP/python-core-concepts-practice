# Creating two sets
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print("Set A:", A)
print("Set B:", B)

#  add() - Add one element
A.add(50)
print("Add:", A)

#  update() - Add multiple elements
A.update([60, 70])
print("Update:", A)

#  remove() - Remove an element
A.remove(70)
print("Remove:", A)

#  discard() - Remove an element safely
A.discard(100)
print("Discard:", A)

#  union() - Combine two sets
print("Union:", A.union(B))

#  intersection() - Find common elements
print("Intersection:", A.intersection(B))

#  difference() - Find elements only in A
print("Difference:", A.difference(B))

#  symmetric_difference() - Find non-common elements
print("Symmetric Difference:", A.symmetric_difference(B))

#  copy() - Copy a set
C = A.copy()
print("Copy:", C)

#  clear() - Remove all elements
C.clear()
print("Clear:", C)