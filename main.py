from contact_book import ContactBook

book = ContactBook()

print(book.load())

MENU = """
=========================
      CONTACT BOOK
=========================

1. Add Contact
2. Search Contact
3. Edit Contact
4. Delete Contact
5. Show Contacts
6. Exit
"""


def get_main_choice():
    return int(input(MENU + "\nPlease enter the serial number corresponding to the action you wish to perform: "))


def get_search_choice():
    return int(input(
        "\nPlease specify how you would like to identify the contact by providing the respective serial number."
        "\n1. Name"
        "\n2. Number"
        "\n3. Email"
        "\n\nEnter your choice: "
    ))


def get_identifier(choice):
    if choice == 1:
        return input("\nPlease enter the name: ").strip(), None, None

    elif choice == 2:
        return None, input("\nPlease enter the number: ").strip(), None

    elif choice == 3:
        return None, None, input("\nPlease enter the email: ").strip()

    return None, None, None


def get_edit_choice():
    return int(input(
        "\nPlease specify the field you would like to edit."
        "\n1. Name"
        "\n2. Number"
        "\n3. Email"
        "\n\nEnter your choice: "
    ))


while True:
    try:
        user_input = get_main_choice()
    except ValueError:
        print("\nPlease enter a valid serial number.\n")
        continue

    if user_input == 1:

        print(
            "\nPlease enter the contact details below."
            "\nThe Name and Number fields are required."
            "\nThe Email field is optional.\n"
        )

        name = input("Name   : ").strip()
        number = input("Number : ").strip()
        email = input("Email  : ").strip()

        if not name or not number:
            print("\nThe Name and Number fields cannot be left empty.\n")
            continue

        if email:
            book.add_contact(name, number, email)
        else:
            book.add_contact(name, number)

        print("\nThe contact has been added successfully.\n")

    elif user_input == 2:
        try:
            search_choice = get_search_choice()
        except ValueError:
            print("\nPlease enter a valid serial number.\n")
            continue

        name, number, email = get_identifier(search_choice)

        if search_choice not in (1, 2, 3):
            print("\nPlease enter a valid option from the menu.\n")
            continue

        print()
        print(book.search(name, number, email))
        print()

    elif user_input == 3:
        try:
            search_choice = get_search_choice()
        except ValueError:
            print("\nPlease enter a valid serial number.\n")
            continue

        name, number, email = get_identifier(search_choice)

        if search_choice not in (1, 2, 3):
            print("\nPlease enter a valid option from the menu.\n")
            continue

        try:
            edit_choice = get_edit_choice()

            if edit_choice not in (1, 2, 3):
                print("\nPlease enter a valid option from the menu.\n")
                continue

            if name is not None:
                confirmation = "y"

                if edit_choice == 1:
                    change = input("New Name: ")
                    if change in book.contacts:
                        confirmation = input("This will override the previous contact with this name." \
                        "\nAre you sure you want to proceed? (y/n): ")
            
                elif edit_choice == 2:
                    change = input("New Contact: ")
                    
                elif edit_choice == 3:
                    change = input("New Email: ")

            elif number is not None:
                confirmation = "y"

                if edit_choice == 1:
                    change = input("New Name: ")
                    if change in book.contacts:
                        confirmation = input("This will override the previous contact with this name." \
                        "\nAre you sure you want to proceed? (y/n): ")

                elif edit_choice == 2:
                    change = input("New Contact: ")

                elif edit_choice == 3:
                    change = input("New Email: ")
                    
            elif email is not None:
                confirmation = "y"

                if edit_choice == 1:
                    change = input("New Name: ")
                    if change in book.contacts:
                        confirmation = input("This will override the previous contact with this name." \
                        "\nAre you sure you want to proceed? (y/n): ")

                elif edit_choice == 2:
                    change = input("New Contact: ")

                elif edit_choice == 3:
                    change = input("New Email: ")

            
        except ValueError:
            print("\nPlease enter a valid serial number.\n")
            continue
        
        if confirmation.lower().strip() == "y":
            print()
            print(book.edit(edit_choice, name, number, email, change))
            print()

        else:
            print()
            print("Editing has been cancelled.")
            print()

    elif user_input == 4:
        try:
            search_choice = get_search_choice()
        except ValueError:
            print("\nPlease enter a valid serial number.\n")
            continue

        name, number, email = get_identifier(search_choice)

        if search_choice not in (1, 2, 3):
            print("\nPlease enter a valid option from the menu.\n")
            continue

        confirm = input(
            "\nAre you sure you wish to delete this contact? (Y/N): "
        ).strip().lower()

        if confirm == "y":
            print()
            deleted = book.delete(name, number, email)
            
            if deleted == "Contact not found":
                print(deleted)
            else:
                print("\nThe contact has been deleted successfully.\n")
        
        else:
            print("\nThe delete operation has been cancelled.\n")

    elif user_input == 5:
        print()
        print(book)
        print()

    elif user_input == 6:
        print(book.save())
        print("Contact book exited")
        break

    else:
        print("\nPlease enter a valid serial number from the menu.\n")