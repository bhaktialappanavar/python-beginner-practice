# Exercise 10: Check Whether Two Strings are Anagrams


str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

str1 = str1.replace(" ", "").lower()
str2 = str2.replace(" ", "").lower()

if sorted(str1) == sorted(str2):
    print("Anagram strings")
else:
    print("Not anagram strings")

# output
# Enter first string: listen
# Enter second string: silent
# Anagram strings