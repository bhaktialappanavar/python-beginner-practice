# Exercise 06: Find the Sum of Digits of a Number


num = int(input("Enter a number: "))
num = abs(num)
total = 0

while num > 0:
    digit = num % 10
    total += digit
    num //= 10

print("Sum of digits:", total)

# output
# Enter a number: 1234
# Sum of digits: 10