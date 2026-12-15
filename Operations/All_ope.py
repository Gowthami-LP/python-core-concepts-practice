# Arithmetic
a = 10
b = 3

print("Arithmetic")
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# Comparison
print("\nComparison")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# Assignment
print("\nAssignment")
x = 10
x += 5
print(x)

x -= 2
print(x)

x *= 2
print(x)

x /= 2
print(x)


# Logical
print("\nLogical")
age = 25
salary = 30000

print(age >= 18 and salary >= 20000)
print(age >= 18 or salary >= 50000)
print(not age < 18)


# Membership
print("\nMembership")
numbers = [10, 20, 30, 40]

print(20 in numbers)
print(50 not in numbers)


# Identity
print("\nIdentity")
list1 = [1, 2, 3]
list2 = list1

print(list1 is list2)
print(list1 is not list2)


# Bitwise
print("\nBitwise")
p = 5
q = 3

print(p & q)
print(p | q)
print(p ^ q)
print(~p)
print(p << 1)
print(p >> 1)