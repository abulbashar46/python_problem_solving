# Without using a third variable, swap two numbers.


a = int(input("Enter a number: "))
b = int(input("Enter a number: "))


print("\nBefore swapping:")
print("a =", a)
print("b =", b)

a, b = b, a

print("\nAfter swapping:")
print("a =", a)
print("b =", b)