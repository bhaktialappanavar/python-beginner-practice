# Exercise 08: Find the Largest of Three Numbers Using a Function

def find_largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

print("Largest Number:", find_largest(num1, num2, num3))

# output
# Enter first number: 25
# Enter second number: 45
# Enter third number: 30
# Largest Number: 45