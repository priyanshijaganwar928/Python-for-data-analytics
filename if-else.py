# 1. Even or odd
num = int(input("Enter a number:"))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# 2. Positive, Negative or Zero
num = int(input("\nEnter a number:"))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# 3. Largest of two numbers
a = int(input("\nEnter first number:"))
b = int(input("Enter second number:"))

if a > b:
    print("First number is greater")
elif b > a:
    print("Second number is greater")
else:
    print("Both numbers are equal")

# 4. Pass or Fail
marks = int(input("\nEnter your marks:"))

if marks >= 33:
    print("Pass")
else:
    print("Fail")