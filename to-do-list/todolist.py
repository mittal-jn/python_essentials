import datetime  # gives us the date type so we can store real dates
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
