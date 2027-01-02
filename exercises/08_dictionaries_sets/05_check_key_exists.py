# Exercise 05: Check Whether a Key Exists in a Dictionary

student = {
    "name": "Rahul",
    "age": 21,
    "marks": 85
}

key = input("Enter a key to search: ")

if key in student:
    print("Key Found")
else:
    print("Key Not Found")

# output
# Enter a key to search: age
# Key Found