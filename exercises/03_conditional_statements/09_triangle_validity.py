# Exercise 09: Check Whether Three Sides Form a Valid Triangle

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("Valid triangle")
else:
    print("Invalid triangle")

# output
# Enter first side: 5
# Enter second side: 6
# Enter third side: 7
# Valid triangle