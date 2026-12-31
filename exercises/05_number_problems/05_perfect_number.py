# Exercise 05: Check Whether a Number is Perfect


num = int(input("Enter a number: "))
total = 0

if num <= 0:
    print("Not a perfect number")
else:
    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        print("Perfect number")
    else:
        print("Not a perfect number")

# output
# Enter a number: 28
# Perfect number