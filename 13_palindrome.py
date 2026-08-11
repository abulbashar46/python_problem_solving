# Check Palindrome

s = input("Enter a string: ")

reverse_string = s[::-1]

if (reverse_string == s):
    print(f"The string '{s}' is a palindrome.")

else:
    print(f"The string '{s}' is not a palindrome.")