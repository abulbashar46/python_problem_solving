# Count Vowels

s = input("Enter a string: ")

count = 0
vowels = "aeiouAEIOU"

for ch in s:
    if ch in vowels:
        count += 1


print(f"The number of vowels in the string '{s}' is: {count}")