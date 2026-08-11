# Count Frequency of Each Element

l = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]

unique_elements = set(l)
for num in unique_elements:
    print(num, l.count(num))