# Exercise 10: Find Factorial Using Recursion

def factorial(num):
    if num == 0 or num == 1:
        return 1

    return num * factorial(num - 1)


number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(number))

# output
# Enter a number: 5
# Factorial: 120