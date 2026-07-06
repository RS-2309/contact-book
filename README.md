# Contact Book

A terminal-based Contact Book application written in Python.

This project allows users to manage contacts using a simple command-line interface. Contacts can be added, searched, edited, deleted, displayed, and permanently saved using JSON.

---

## Features

- Add new contacts
- Search contacts
    - By Name
    - By Phone Number
    - By Email
- Edit existing contacts
- Delete contacts
- Display all contacts
- Save contacts to a JSON file
- Automatically load saved contacts on startup

---

## Project Structure

```text
contact-book/
│
├── main.py
├── contact_book.py
├── contacts.json
├── .gitignore
└── README.md
```

---

## Files

### main.py

Contains the user interface and menu system.

Responsibilities:

- Display menus
- Handle user input
- Call the appropriate ContactBook methods

---

### contact_book.py

Contains the `ContactBook` class.

Responsibilities:

- Store contacts
- Search contacts
- Edit contacts
- Delete contacts
- Save contacts
- Load contacts

---

### contacts.json

Stores contacts permanently using JSON.

This file is automatically created or updated when contacts are saved.

---

## Example

```
=========================
      CONTACT BOOK
=========================

1. Add Contact
2. Search Contact
3. Edit Contact
4. Delete Contact
5. Show Contacts
6. Exit
```

---

## Concepts Used

- Classes & Objects
- Dictionaries
- Lists
- JSON File Handling
- Exception Handling
- Loops
- Functions
- Conditional Statements
- Object-Oriented Programming (OOP)

---

## Future Improvements

- Prevent duplicate phone numbers
- Contact sorting
- Favorite contacts
- Import / Export contacts
- Unit tests
- Search using partial names
- Phone number validation
- Email validation

---

## Author

**Reyansh Saxena**