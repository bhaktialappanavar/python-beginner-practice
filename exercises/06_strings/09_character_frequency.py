# Exercise 09: Find the Frequency of Each Character in a String


text = input("Enter a string: ")

text = text.lower()
frequency = {}

for char in text:
    if char != " ":
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

for char, count in frequency.items():
    print(char, ":", count)

# output
# Enter a string: hello
# h : 1
# e : 1
# l : 2
# o : 1