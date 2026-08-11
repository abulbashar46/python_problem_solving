# Take input from user and print its datatype after converting it to:


value = input("Enter a value: ")

int_value = int(value)
float_value = float(value)
str_value = str(value)

print("Integer:", int_value)
print("Data type:", type(int_value))

print("Float:", float_value)
print("Data type:", type(float_value))

print("String:", str_value)
print("Data type:", type(str_value))