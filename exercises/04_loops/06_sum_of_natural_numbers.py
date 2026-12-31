# Exercise 06: Find the Sum of Natural Numbers

n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)

# output
# Enter a number: 5
# Sum: 15