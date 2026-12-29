# Exercise 05: Calculate Simple Interest

principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))

simple_interest = (principal * rate * time) / 100

print("Simple Interest:", simple_interest)

# output
# Enter principal amount: 10000
# Enter rate of interest: 5
# Enter time in years: 2
# Simple Interest: 1000.0