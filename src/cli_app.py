from src.contact_manager import ContactManager

def run_cli():
    manager = ContactManager()

    while True:
        print("\n--- Contact Book ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            email = input("Enter Email: ")
            address = input("Enter Address: ")
            manager.add_contact(name, phone, email, address)

        elif choice == '2':
            contacts = manager.get_contacts()
            if not contacts:
                print("No contacts found.")
            else:
                print("\n--- Contact List ---")
                for i, contact in enumerate(contacts):
                    print(f"{i+1}. {contact['name']} - {contact['phone']}")

        elif choice == '3':
            query = input("Enter name or phone to search: ")
            results = manager.search_contacts(query)
            if results:
                print("\n--- Search Results ---")
                for contact in results:
                    print(f"Name: {contact['name']}")
                    print(f"Phone: {contact['phone']}")
                    print(f"Email: {contact['email']}")
                    print(f"Address: {contact['address']}")
                    print("-" * 20)
            else:
                print("No contacts found.")

        elif choice == '4':
            try:
                index = int(input("Enter contact number to update: ")) - 1
                name = input("Enter New Name: ")
                phone = input("Enter New Phone: ")
                email = input("Enter New Email: ")
                address = input("Enter New Address: ")
                manager.update_contact(index, name, phone, email, address)
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == '5':
            try:
                index = int(input("Enter contact number to delete: ")) - 1
                manager.delete_contact(index)
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == '6':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
