contacts={}

def is_valid(phone):
    # Check if the phone number is valid (only digits and length 10)
    return phone.isdigit() and len(phone) == 10
#Add function
def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    #print(repr(name))
    if name == "":
        print("Name cannot be empty.")
        return
    if name in contacts:
        print(f"Contact '{name}' already exists.")
        return
    for existing_name in contacts:
        if existing_name.lower() == name.lower():
            print(f"Contact '{name}' already exists (case-insensitive match).")
            return
    phone = input("Enter contact phone number: ").strip()
    if phone == "":
        print("Phone number cannot be empty.")
        return
    if not is_valid(phone):
        print("Invalid phone number. Please enter a 10-digit number.")
        return
    contacts[name] = phone
    #print(contacts)

    #View contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("Contacts:")
    #Sorted contacts by name
    for name, phone in sorted(contacts.items(), key=lambda item: item[0].lower()):
        print(f"Name: {name}, Phone: {phone}")

# Search Contacts
def search_contact(contacts):
    search_name = input("Enter contact name to search: ").strip()
    if search_name == "":
        print("Search name cannot be empty.")
        return
    found_contacts = {name: phone for name, phone in contacts.items() if search_name.lower() in name.lower()}
    if not found_contacts:
        print(f"No contacts found matching '{search_name}'.")
        return
    print("Search Results:")
    for name, phone in sorted(found_contacts.items(), key=lambda item: item[0].lower()):
        print(f"Name: {name}, Phone: {phone}")

#Delete contacts
def delete_contact(contacts):
    delete_name = input("Enter contact name to delete: ").strip()
    if delete_name == "":
        print("Delete name cannot be empty.")
        return
    for name in list(contacts.keys()):
        if name.lower() == delete_name.lower():
            del contacts[name]
            print(f"Contact '{name}' deleted.")
            return
    print(f"No contact found with the name '{delete_name}'.")
        
while True:
    print("Contact Book Menu:")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    # Read Choice from User
    try:
        choice = int(input("Enter your choice (1-5): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if choice < 1 or choice > 5:
        print("Invalid choice. Please enter a number between 1 and 5.")
        continue
    if choice == 1:
        add_contact(contacts)
    elif choice == 2:
        view_contacts(contacts)
    elif choice == 3:
        search_contact(contacts)
    elif choice == 4:
        delete_contact(contacts)
    elif choice == 5:
        print("Goodbye!")
        break
