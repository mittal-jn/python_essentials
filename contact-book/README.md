# Contact Book (Python Essentials 1 Project)

A console application to add, view, search and delete contacts.

## How to run

```
python contact_book.py
```

## Features

- **Add** a contact (name and phone number). Empty names/phones are rejected, duplicate names are blocked (case-insensitive), and the phone number is validated.
- **View** all contacts in alphabetical order, or a message if the list is empty.
- **Search** by full or partial name (case-insensitive), with a message if nothing matches.
- **Delete** a contact by name (case-insensitive), with a message if it is not found.
- **Menu loop** that repeats after every action. Invalid menu input (text, empty, or a number outside 1-5) shows an error and the menu again. Option 5 exits.

## How the program is structured

| Function                   | Purpose                                                                                                   |
| -------------------------- | --------------------------------------------------------------------------------------------------------- |
| `is_valid_phone(phone)`    | Returns `True` if the phone number is digits only and 7-15 characters long, otherwise `False`.            |
| `add_contact(contacts)`    | Asks for a name and phone, checks for empty input, duplicates and a valid phone, then stores the contact. |
| `view_contacts(contacts)`  | Prints all contacts sorted alphabetically (ignoring capitalisation), or says the list is empty.           |
| `search_contact(contacts)` | Asks for a name or part of a name and prints every contact that contains it.                              |
| `delete_contact(contacts)` | Asks for a name and deletes that contact if it exists.                                                    |

## Data flow

The `contacts` dictionary (`{name: phone}`) is created once, above the main `while` loop. The loop prints the menu, reads the user's choice inside a `try/except`, checks that it is between 1 and 5, and then an `if/elif` chain calls the matching function and passes the dictionary to it. Because a dictionary is mutable, `add_contact` and `delete_contact` change the same dictionary the loop holds. Choosing 5 runs `break`, which ends the loop and the program.

## Concepts used

- Dictionary (names are unique keys, phone numbers are values)
- `while` loop (menu) and `for` loops (search, delete, view, duplicate check)
- Conditionals (`if` / `elif` / `else`)
- `try` / `except` (converting the menu input to an integer)
- Functions with parameters and return values
- String methods (`strip`, `lower`, `isdigit`) and `sorted` with `key=str.lower`

## Challenges and how I solved them

1. **(Problem 1):** I saw that the program didn't handle case-insensitive comparisons properly for contact names. I tried using the `lower()` method on both the input and the stored names to ensure consistency. What fixed it was implementing a case-insensitive check when adding, searching, and deleting contacts.
2. **(Problem 2):** I saw that the program didn't validate phone numbers properly. I tried adding a check to ensure the phone number contains only digits and is within the expected length. What fixed it was implementing a `is_valid_phone` function and calling it in `add_contact`.
3. **(Problem 3):** I saw that the program didn't handle empty input for contact names and phone numbers. I tried adding checks to ensure these fields are not empty. What fixed it was implementing validation checks in `add_contact`.

## Testing

A full test run is in `interaction_log.txt`. It shows adding contacts, a duplicate attempt, viewing, a successful and an unsuccessful search, deleting, invalid menu input, and exit.

## Development process

I built the program one step at a time on separate Git branches, with one pull request per step (menu loop, `add_contact`, duplicates and phone validation, view, search, delete, menu validation).

## Use of AI assistance

I used an AI assistant (Claude) as a tutor to explain concepts, suggest tests, and help me debug and use Git. I wrote and ran the code myself.
