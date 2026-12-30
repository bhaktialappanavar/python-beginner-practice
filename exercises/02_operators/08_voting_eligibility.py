
age = int(input("Enter your age: "))
citizen = input("Are you an Indian citizen? (yes/no): ")

if age >= 18 and citizen.lower() == "yes":
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# Enter your age: 21
# Are you an Indian citizen? (yes/no): yes
# Eligible to vote