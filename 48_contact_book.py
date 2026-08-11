# Contact Book

# Features:

# Add Contact
# Search Contact
# Delete Contact
# Update Contact

contact = {}

while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Update Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter contact name : ")
        phone = input("Enter phone no. : ")
        contact[name] = phone
        print(contact)

    elif choice == "2" :
        name = input("Enter contact name to search : ")

        if name in contact:
            print(f"phone number : {contact[name]}")
            print("Contact exist")
        else:
            print("contact not found")

    elif choice == "3":
        name = input("Enter contact name to delete: ")

        if name in contact:
            del contact[name]
            print(f"{name} contact deleted successfully!")
        else:
            print(f"{name} contact is not in the contact book.")

    elif choice == "4":
        name = input("Enter contact name to update: ")

        if name in contact:
            new_phone = input("Enter new phone: ")
            contact[name] = new_phone
            print("Contact updated successfully.")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Exiting contact Book.")
        break







