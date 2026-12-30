# Exercise 03: Find Remainder Using Modulus Operator

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num2 != 0:
    print("Remainder:", num1 % num2)
else:
    print("Cannot divide by zero")

# output
# Enter first number: 17
# Enter second number: 5
# Remainder: 2