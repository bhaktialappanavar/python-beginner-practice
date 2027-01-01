# Exercise 04: Count Vowels and Consonants in a String


text = input("Enter a string: ")

vowels = 0
consonants = 0

for char in text.lower():
    if char.isalpha():
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)

# output
# Enter a string: Hello World
# Vowels: 3
# Consonants: 7