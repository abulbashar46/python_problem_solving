# Separate Even and Odd Numbers

l = [2, 15, 17, 22, 66, 103, 54]

even_numbers = []
odd_numbers = []

for num in l:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print(f"even number is: {even_numbers}")
print(f"odd number is: {odd_numbers}")