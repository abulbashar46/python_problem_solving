# Find Sum of All Elements

l = [5, 25, 214, 52, 47]

total_sum = sum(l)
print(f"The sum of all elements in the list is: {total_sum}")


# by using for loop

l = [5, 25, 214, 52, 47]
total_sum = 0  

for num in l:
    total_sum += num

print(total_sum)