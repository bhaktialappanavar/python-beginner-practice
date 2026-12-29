# Exercise 10: Convert Seconds into Hours, Minutes and Seconds

total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)

# output
# Enter total seconds: 3675
# Hours: 1
# Minutes: 1
# Seconds: 15