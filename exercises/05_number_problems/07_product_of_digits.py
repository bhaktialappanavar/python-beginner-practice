# Exercise 07: Find the Product of Digits of a Number


num = int(input("Enter a number: "))
num = abs(num)
product = 1

if num == 0:
    product = 0
else:
    while num > 0:
        digit = num % 10
        product *= digit
        num //= 10

print("Product of digits:", product)

# output
# Enter a number: 234
# Product of digits: 24