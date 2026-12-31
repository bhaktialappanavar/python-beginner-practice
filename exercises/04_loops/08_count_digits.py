# Exercise 08: Count the Number of Digits in a Number

num = int(input("Enter a number: "))
count = 0

for digit in str(abs(num)):
    count += 1

print("Number of digits:", count)

# output
# Enter a number: 12345
# Number of digits: 5