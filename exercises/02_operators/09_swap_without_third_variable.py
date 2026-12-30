# Exercise 09: Swap Two Numbers Without Using a Third Variable

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("After swapping:")
print("First number:", a)
print("Second number:", b)

# output
# Enter first number: 10
# Enter second number: 20
# After swapping:
# First number: 20
# Second number: 10