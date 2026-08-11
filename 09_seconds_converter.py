# Convert total seconds into:
# Hours
# Minutes
# Seconds


total_seconds = int(input("Enter total seconds: "))

h = total_seconds // 3600
m = (total_seconds % 3600) // 60
s = total_seconds % 60

print(f"{total_seconds} seconds is equal to {h} hours, {m} minutes, and {s} seconds.")