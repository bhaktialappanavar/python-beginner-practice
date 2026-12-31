# Exercise 02: Print Prime Numbers in a Given Range

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Prime numbers:")

for num in range(max(2, start), end + 1):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num)

# output
# Enter starting number: 1
# Enter ending number: 20
# Prime numbers:
# 2
# 3
# 5
# 7
# 11
# 13
# 17
# 19
