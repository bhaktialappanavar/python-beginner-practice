# Exercise 03: Check Whether a Number is Palindrome


num = int(input("Enter a number: "))
original = num
reverse = 0

if num < 0:
    print("Not a palindrome number")
else:
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10

    if original == reverse:
        print("Palindrome number")
    else:
        print("Not a palindrome number")

# output
# Enter a number: 121
# Palindrome number