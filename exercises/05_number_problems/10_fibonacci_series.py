# Exercise 10: Generate the Fibonacci Series


n = int(input("Enter the number of terms: "))

a = 0
b = 1

if n <= 0:
    print("Please enter a positive number")
else:
    print("Fibonacci series:")

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

# output
# Enter the number of terms: 7
# Fibonacci series:
# 0 1 1 2 3 5 8