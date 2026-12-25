# 1: Print numbers from 1 to 10
print("Numbers from 1 to 10:")
for i in range(1, 11):
    print(i)

# 2: Print even numbers
print("\nEven numbers from 1 to 20:")
for i in range(2, 21, 2):
    print(i)

# 3: Print odd numbers
print("\nOdd numbers from 1 to 20:")
for i in range(1, 21, 2):
    print(i)

# 4: Multiplication table
num = int(input("\nEnter a number:"))

print("multiplication table of", num)

for i in range(1,11):
    print(num, "x", i, "=", num*i)

# 5: sum of numbers from 1 to 10
total = 0
for i in range(1,11):
    total += i
print("\nsum of numbers:", total)

# 6: loop through a string
name = "Python"
print("\nletters in python:")
for letter in name:
    print(letter)