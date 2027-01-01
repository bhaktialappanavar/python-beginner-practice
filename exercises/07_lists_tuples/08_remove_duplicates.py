# Exercise 08: Remove Duplicate Elements from a List

numbers = [10, 20, 10, 30, 20, 40, 30]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("List Without Duplicates:", unique_numbers)

# output
# List Without Duplicates: [10, 20, 30, 40]