# Exercise 03: Check Whether a String is a Palindrome


text = input("Enter a string: ")
text = text.lower()
if text == text[::-1]:
    print("Palindrome string")
else:
    print("Not a palindrome string")

# output
# Enter a string: Madam
# Palindrome string