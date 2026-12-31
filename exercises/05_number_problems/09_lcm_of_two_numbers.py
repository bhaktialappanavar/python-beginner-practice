# Exercise 09: Find the Least Common Multiple (LCM) of Two Numbers


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = abs(a)
y = abs(b)

if x == 0 or y == 0:
    lcm = 0
else:
    p = x
    q = y

    while q != 0:
        p, q = q, p % q

    lcm = (x * y) // p

print("LCM:", lcm)

# output
# Enter first number: 12
# Enter second number: 18
# LCM: 36