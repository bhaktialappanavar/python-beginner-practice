# Exercise 10: Calculate the Power of a Number Using a Loop

base = int(input("Enter base: "))
exponent = int(input("Enter exponent: "))
result = 1

if exponent < 0:
    print("Please enter a non-negative exponent")
else:
    for i in range(exponent):
        result *= base

    print("Result:", result)

# output
# Enter base: 2
# Enter exponent: 5
# Result: 32