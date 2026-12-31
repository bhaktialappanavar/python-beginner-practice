# Exercise 07: Find the Factorial of a Number

num = int(input("Enter a number: "))
factorial = 1

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, num + 1):
        factorial *= i

    print("Factorial:", factorial)

# output
# Enter a number: 5
# Factorial: 120