# Exercise 06: Find Factorial Using a Function

def factorial(num):
    result = 1

    for i in range(1, num + 1):
        result *= i

    return result


number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(number))

# output
# Enter a number: 5
# Factorial: 120