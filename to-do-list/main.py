import todolist

FILENAME = "tasks.csv"  # the file where tasks are stored

def ask_for_number(prompt):
    """Ask the user for a number, and return it as an integer."""
    text = input(prompt)
    try:
            return int(text) - 1  # Convert to zero-based index
    except ValueError:
            print("Please enter a valid number.")
            return None

def show_menu():
        """Display the menu options."""
        print("\n--- To-Do List Menu ---")
        print("(A). Add a task")
        print("(C). Complete a task")
        print("(D). Delete a task")
        print("(L). List tasks")
        print("(Q). Quit")

#Main function
def main():
    task_list = todolist.load_tasks(FILENAME)  # Load tasks saved from earlier runs

    while True:
        show_menu()
        choice = input("Choose an option (A-E): ")

        if choice == "A":
            title = input("Enter the task title: ")
            due_date = input("Enter the due date (YYYY-MM-DD) or leave blank: ")
            todolist.add_task(task_list, title, due_date)

        elif choice == "C":
            index = ask_for_number("Enter the task number to complete: ")
            if index is not None:
                todolist.complete_task(task_list, index)

        elif choice == "D":
            index = ask_for_number("Enter the task number to delete: ")
            if index is not None:
                todolist.delete_task(task_list, index)

        elif choice == "L":
            todolist.list_tasks(task_list)

        elif choice == "Q":
            save = input("Save tasks before quitting? (Y/N): ").strip().upper()
            if save == "Y":
                todolist.save_tasks(task_list, FILENAME)
            print("Exiting the to-do list application.")
            break

        else:
            print("Invalid option. Please choose a letter between A and Q.")

if __name__ == "__main__":
    main()