# Simple Interest
# Take Principal, Rate and Time from the user.

p = float(input("Enter the principal amount: "))
r = float(input("Enter the rate of interest : "))
t = float(input("Enter the time in years: "))

si = (p * r * t) / 100

print(f"Simple Interest is: {si}")