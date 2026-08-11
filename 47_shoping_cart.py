# Shopping Cart

# Features:

# Add Item
# Remove Item
# Show Cart
# Count Items

cart = []

while True:
    print("\n--- Shopping Cart ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Show Cart")
    print("4. Count Items")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        cart.append(item)
        print(f"{item} added to cart.")

    elif choice == "2":
        item = input("Enter item to remove: ")

        if item in cart:
            cart.remove(item)
            print(f"{item} removed from cart.")
        else:
            print(f"{item} is not in the cart.")

    elif choice == "3":
        print(f"Your cart: {cart}")

    elif choice == "4":
        print(f"Total items: {len(cart)}")

    elif choice == "5":
        print("Thank you for using the shopping cart!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 5.")


