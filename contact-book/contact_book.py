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
    print(contacts)

while True:
    print("Contact Book Menu:")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

# Read Choice from User
    choice = input("Enter your choice (1-5): ")
    if choice == '1':
        add_contact(contacts)
    elif choice == '2':
        print("View Selected")
    elif choice == '3':
        print("Search Selected")
    elif choice == '4':
        print("Delete Selected")
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
