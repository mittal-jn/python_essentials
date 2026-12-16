#add number and append to list
#(a) Add a number: Prompt the user for an integer and append it to the list.
#(b) Remove a number: Prompt for an index and attempt to remove the element at that index using list.pop(index).
#(c) Display the list: Print the current list of numbers.
#(d) Quit: Exit the program.


def main():
    numbers = []
    while True:
        print("Menu:")
        print("1. Add a number")
        print("2. Remove a number")
        print("3. Display the list")
        print("4. Quit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            try:
                num = int(input("Enter an integer to add: "))
                numbers.append(num)
                print(f"{num} added to the list.")
            except ValueError:
                print("Invalid input. Please enter an integer.")
        
        elif choice == '2':
            try:
                index = int(input("Enter the index of the number to remove: "))
                removed_num = numbers.pop(index)
                print(f"{removed_num} removed from the list.")
            except (ValueError, IndexError):
                print("Invalid index. Please enter a valid index.")
        
        elif choice == '3':
            print("Current list of numbers:", numbers)
        
        elif choice == '4':
            print("Exiting the program.")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
