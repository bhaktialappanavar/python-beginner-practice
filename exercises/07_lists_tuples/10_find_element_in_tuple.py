# Exercise 10: Search for an Element in a Tuple

numbers = (10, 20, 30, 40, 50)
search = int(input("Enter a number to search: "))
if search in numbers:
    print("Element Found")
else:
    print("Element Not Found")

# output
# Enter a number to search: 30
# Element Found