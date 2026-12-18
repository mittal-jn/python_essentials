import todolist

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
        print("(B). Complete a task")
        print("(C). Delete a task")
        print("(D). List tasks")
        print("(E). Exit")

#Main function
def main():
    task_list = []  # Start with an empty list of tasks

    while True:
        show_menu()
        choice = input("Choose an option (A-E): ")

        if choice == "A":
            title = input("Enter the task title: ")
            due_date = input("Enter the due date (YYYY-MM-DD) or leave blank: ")
            todolist.add_task(task_list, title, due_date)

        elif choice == "B":
            index = ask_for_number("Enter the task number to complete: ")
            if index is not None:
                todolist.complete_task(task_list, index)

        elif choice == "C":
            index = ask_for_number("Enter the task number to delete: ")
            if index is not None:
                todolist.delete_task(task_list, index)

        elif choice == "D":
            todolist.list_tasks(task_list)

        elif choice == "E":
            print("Exiting the to-do list application.")
            break

        else:
            print("Invalid option. Please choose a letter between A and E.")