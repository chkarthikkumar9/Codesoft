def display_menu():
    print("\nContact Book Menu:")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    print("Contact added.")

def view_contacts(contacts):
    if not contacts:
        print("No contacts to display.")
    else:
        print("\nContact List:")
        for idx, contact in enumerate(contacts, start=1):
            print(f"{idx}. {contact['name']} - {contact['phone']}")

def search_contact(contacts):
    query = input("Enter name or phone number to search: ").lower()
    found = [c for c in contacts if query in c['name'].lower() or query in c['phone']]
    if found:
        for idx, contact in enumerate(found, start=1):
            print(f"{idx}. {contact['name']} - {contact['phone']} - {contact['email']} - {contact['address']}")
    else:
        print("No contact found.")

def update_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        idx = int(input("Enter contact number to update: ")) - 1
        if 0 <= idx < len(contacts):
            contact = contacts[idx]
            print("Leave blank to keep current value.")
            name = input(f"Name ({contact['name']}): ") or contact['name']
            phone = input(f"Phone ({contact['phone']}): ") or contact['phone']
            email = input(f"Email ({contact['email']}): ") or contact['email']
            address = input(f"Address ({contact['address']}): ") or contact['address']
            contacts[idx] = {"name": name, "phone": phone, "email": email, "address": address}
            print("Contact updated.")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Invalid input.")

def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        idx = int(input("Enter contact number to delete: ")) - 1
        if 0 <= idx < len(contacts):
            removed = contacts.pop(idx)
            print(f"Deleted contact {removed['name']}.")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Invalid input.")

def main():
    contacts = []
    while True:
        display_menu()
        choice = input("Select an option: ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Exiting Contact Book.")
            break
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()
