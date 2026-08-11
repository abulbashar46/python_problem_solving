# Password Validator

# Check whether password contains:

# At least 8 characters
# One uppercase letter
# One lowercase letter
# One digit

while True:
    password = input("Enter your password: ")



    has_upper = False
    has_lower = False
    has_digit = False

    for ch in password:
        if ch.isupper():
            has_upper = True

        if ch.islower():
            has_lower = True

        if ch.isdigit():
            has_digit = True

    if len(password) >=8 and has_upper and has_lower and has_digit :
        print("Password is valid.")
        break
    else:
        print("Invalid Password. Try again.")
    


