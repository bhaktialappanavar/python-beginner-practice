# Exercise 09: Reverse a Number

num = int(input("Enter a number: "))
reverse = 0

for digit in str(abs(num)):
    reverse = reverse * 10 + int(digit)

if num < 0:
    reverse = -reverse

print("Reversed number:", reverse)

# output
# Enter a number: 12345
# Reversed number: 54321