contacts={}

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
        print("Add Selected")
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
