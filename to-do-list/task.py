import datetime  # gives us the date type so we can store real dates


class Task:
    """Represents ONE to-do item."""

    # __init__ runs automatically whenever we write Task(...).
    # "self" means "this particular task object".
    def __init__(self, title, due_date=None, completed=False):
        self.title = title            # short description, e.g. "Buy milk"
        self.due_date = due_date      # a datetime.date, or None if no due date
        self.completed = completed    # True = done, False = not done yet

    def __str__(self):
        # Pick the checkbox: [X] when done, [-] when not done
        status = "[X]" if self.completed else "[-]"

        # Only mention the due date if there is one
        if self.due_date:
            return f"{status} {self.title} (due {self.due_date})"
        return f"{status} {self.title}"