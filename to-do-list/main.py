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
        print("1. Add a task")
        print("2. Complete a task")
        print("3. Delete a task")
        print("4. List tasks")
        print("5. Exit")