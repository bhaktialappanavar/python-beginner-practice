# Exercise 03: Swap Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swapping:")
print("a =", a)
print("b =", b)

temp = a
a = b
b = temp

print("After swapping:")
print("a =", a)
print("b =", b)

# output
# Enter first number: 10
# Enter second number: 20

# Before swapping:
# a = 10
# b = 20

# After swapping:
# a = 20
# b = 10