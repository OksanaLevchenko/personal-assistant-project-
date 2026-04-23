# Personal Assistant CLI

A simple command line application for storing and managing contacts and notes.

## Project features

- Add, edit, delete, and view contacts
- Store phone numbers, email, birthday, and address
- Add, edit, delete, and search notes
- Search contacts by name or phone number
- Search notes by keyword or tag
- Save all data to JSON files
- Data is kept after program restart
- Handles wrong user input without crashing

## Project structure

```text
personal_assistant_project/
├── pyproject.toml
├── README.md
├── src/
│   └── personal_assistant/
│       ├── __init__.py
│       ├── main.py
│       ├── models.py
│       ├── manager.py
│       ├── validators.py
│       └── storage/
│           ├── __init__.py
│           └── json_storage.py
└── tests/
    └── test_manager.py
```

## Installation

### 1. Clone or download the project

```bash
git clone <your-repository-link>
cd personal_assistant_project
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

### 3. Activate virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 4. Install the package

```bash
pip install -e .
```

## Run the program

You can start the assistant from any place in the system after installation:

```bash
assistant-bot
```

Or run it from the project folder:

```bash
python -m personal_assistant.main
```

## Data storage

The application stores data in the user's home directory:

- `~/.personal_assistant/contacts.json`
- `~/.personal_assistant/notes.json`

## Available commands

### General

- `help` - show all commands
- `exit` - close the program

### Contacts

- `add-contact` - add a new contact
- `show-contacts` - show all contacts
- `find-contact` - search contact by name or phone
- `edit-contact` - edit contact fields
- `delete-contact` - delete contact
- `birthdays` - show contacts with birthdays in the next N days

### Notes

- `add-note` - add a new note
- `show-notes` - show all notes
- `find-note` - search note by text or tag
- `edit-note` - edit note
- `delete-note` - delete note

## Example usage

```text
Enter command: add-contact
Name: Anna
Phone: +380991112233
Email: anna@gmail.com
Birthday (YYYY-MM-DD or empty): 2000-05-14
Address: Kyiv
Contact added.
```

## Validation rules

- Name cannot be empty
- Phone must contain 10 to 15 digits and may start with `+`
- Email must look like a real email address
- Birthday format must be `YYYY-MM-DD`
- Note text cannot be empty

## Testing

Run tests with:

```bash
pytest
```

## OOP used in the project

- Classes are used for contacts, notes, and manager logic
- Inheritance is used through common record structure
- Composition is used because the manager works with storage and records

## Author

Created as a final project for Python Programming: Foundations and Best Practices.
