# Arithmetic Operators
a = 10
b = 5

print("Arithmetic Operators:")
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a // b) # Floor Division
print(a % b)  # Modulus
print(a ** b) # Exponentiation

# Comparison Operators
print("\nComparison Operators:")
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to

# Assignment Operators
print("\nAssignment Operators:")
x = 10
x +=5
print("x += 5:", x)
x -= 3
print("x -= 3:", x)

# logical Operators
print("\nLogical Operators:")
print(a > 5 and b < 10)  
print(a > 5 or b < 10)   
print(not(a > 5))

# membership Operators
print("\nMembership Operators:")
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)
print("mango" not in fruits)

# identity Operators
print("\nIdentity Operators:")
x = [1, 2, 3]
y = [1, 2, 3]
z = x
print(x is y)  # False
print(x is z)  # True