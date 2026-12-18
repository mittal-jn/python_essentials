import datetime  # gives us the date type so we can store real dates
import csv  
import os  # lets us check if the file exists before we try to read it
from task import Task  # import the Task class from task.py

#Add task function
def add_task(task_list, title, due_date=None):
    if not title.strip():
        print("Error: a task needs a title.")
        return False
    parsed_date = None
    if due_date:
        try:
            parsed_date = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
        except ValueError:
            print("Error: Invalid date format. Please use YYYY-MM-DD.")
            return False
    """Add a new task to the list."""
    new_task = Task(title.strip(), parsed_date)  # build the object
    task_list.append(new_task)                   # put it in the list
    print(f"Added: {new_task}")
    return True

#Complete task function
def complete_task(task_list, index):
    """Mark a task as completed."""
    try:
        task_list[index].completed = True
        print(f"Completed: {task_list[index]}")
        return True
    except IndexError:
        print("Error: there is no task with that number.")
        return False

#Delete task function
def delete_task(task_list, index):
    """Delete a task from the list."""
    try:
        removed_task = task_list.pop(index)
        print(f"Deleted: {removed_task}")
        return True
    except IndexError:
        print("Error: there is no task with that number.")
        return False

#List task function
def list_tasks(task_list):
    """List all tasks with their status and due dates."""
    if not task_list:
        print("Your to-do list is empty.")
        return

    today = datetime.date.today()
    print("\n--- Your Tasks ---")
    # enumerate gives us (position, item). start=1 so humans see 1, 2, 3...
    for number, task in enumerate(task_list, start=1):
        line = f"{number}. {task}"

        # Overdue = has a due date, that date is before today, and not done
        overdue = (
            task.due_date is not None
            and task.due_date < today
            and not task.completed
        )

        if overdue:
            line += " [OVERDUE]"
        print(line)


#Save task and loading functions
def save_tasks(task_list, filename="tasks.csv"):
    """Write all tasks to a CSV file. Each row = title,due_date,completed"""
    try:
        # "w" = write mode (replaces the old file). newline="" avoids blank
        # lines on Windows. The "with" block closes the file for us.
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for task in task_list:
                # Save no date as an empty string
                due = task.due_date.isoformat() if task.due_date else ""
                writer.writerow([task.title, due, task.completed])
        print(f"Saved {len(task_list)} task(s) to {filename}.")
        return True
    except OSError as error:   # OSError covers most file problems
        print(f"Error: could not save file ({error}).")
        return False


def load_tasks(filename="tasks.csv"):
    """Read tasks from a CSV file and return them as a list of Task objects.
    If the file doesn't exist yet, return an empty list."""
    task_list = []

    # os.path.exists checks the file is there before we try to open it
    if not os.path.exists(filename):
        return task_list

    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) != 3:
                    continue  # skip any broken line
                title, due_text, completed_text = row

                # Turn the saved text back into real Python values
                due = (datetime.date.fromisoformat(due_text)
                       if due_text else None)
                completed = (completed_text == "True")

                task_list.append(Task(title, due, completed))
        print(f"Loaded {len(task_list)} task(s) from {filename}.")
    except (OSError, ValueError) as error:
        print(f"Error: could not read file ({error}). Starting with an empty list.")
        return []

    return task_list