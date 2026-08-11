# Find Smallest Number

l = [5, 25, 214, 52, 47]
smallest = min(l)

print(f"The smallest number in the list is: {smallest}")


# By using for loop to find the smallest number

l = [5, 25, 214, 52, 47]

smallest = l[0]  # Assume the first element is the smallest

for num in l:
    if num < smallest:
        smallest = num

print(f"The smallest number in the list is: {smallest}")