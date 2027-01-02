# Exercise 05: Check Even or Odd Using a Function

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


number = int(input("Enter a number: "))

print("Number is:", check_even_odd(number))

# output
# Enter a number: 15
# Number is: Odd