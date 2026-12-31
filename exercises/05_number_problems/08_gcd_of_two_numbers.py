# Exercise 08: Find the Greatest Common Divisor (GCD) of Two Numbers


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = abs(a)
b = abs(b)

while b != 0:
    a, b = b, a % b

print("GCD:", a)

# output
# Enter first number: 24
# Enter second number: 36
# GCD: 12