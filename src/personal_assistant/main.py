"""Command line interface for the personal assistant."""

from __future__ import annotations

from personal_assistant.manager import AssistantManager


HELP_TEXT = """
Available commands:
  help            - show commands
  add-contact     - add a contact
  show-contacts   - show all contacts
  find-contact    - search contact
  edit-contact    - edit contact
  delete-contact  - delete contact
  birthdays       - show birthdays in next N days
  add-note        - add note
  show-notes      - show all notes
  find-note       - search note
  edit-note       - edit note
  delete-note     - delete note
  exit            - close the program
""".strip()


def ask_input(label: str) -> str:
    """Read input from user."""
    return input(f"{label}: ").strip()


def print_contacts(manager: AssistantManager) -> None:
    """Display all contacts."""
    if not manager.contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(manager.contacts, start=1):
        print(
            f"{index}. {contact.name} | {contact.phone} | "
            f"{contact.email or '-'} | {contact.birthday or '-'} | {contact.address or '-'}"
        )


def print_notes(manager: AssistantManager) -> None:
    """Display all notes."""
    if not manager.notes:
        print("No notes found.")
        return

    for index, note in enumerate(manager.notes, start=1):
        tags_text = ", ".join(note.tags) if note.tags else "-"
        print(f"{index}. {note.title or '(no title)'} | {note.text} | tags: {tags_text}")


def handle_add_contact(manager: AssistantManager) -> None:
    """Handle add contact command."""
    name = ask_input("Name")
    phone = ask_input("Phone")
    email = ask_input("Email")
    birthday = ask_input("Birthday (YYYY-MM-DD or empty)")
    address = ask_input("Address")
    manager.add_contact(name, phone, email, birthday, address)
    print("Contact added.")


def handle_find_contact(manager: AssistantManager) -> None:
    """Handle contact search."""
    keyword = ask_input("Enter name or phone")
    results = manager.find_contacts(keyword)
    if not results:
        print("Nothing found.")
        return

    for contact in results:
        print(f"{contact.name} | {contact.phone} | {contact.email or '-'}")


def handle_edit_contact(manager: AssistantManager) -> None:
    """Handle contact edit."""
    name = ask_input("Contact name")
    print("Leave field empty if you do not want to change it.")
    phone = ask_input("New phone")
    email = ask_input("New email")
    birthday = ask_input("New birthday")
    address = ask_input("New address")
    manager.edit_contact(name, phone, email, birthday, address)
    print("Contact updated.")


def handle_delete_contact(manager: AssistantManager) -> None:
    """Handle contact deletion."""
    name = ask_input("Contact name")
    manager.delete_contact(name)
    print("Contact deleted.")


def handle_birthdays(manager: AssistantManager) -> None:
    """Handle birthdays command."""
    days_text = ask_input("Days")
    days = int(days_text)
    results = manager.upcoming_birthdays(days)
    if not results:
        print("No upcoming birthdays.")
        return

    for contact in results:
        print(f"{contact.name} - {contact.birthday}")


def handle_add_note(manager: AssistantManager) -> None:
    """Handle add note command."""
    title = ask_input("Title")
    text = ask_input("Text")
    tags = ask_input("Tags separated by comma")
    manager.add_note(title, text, tags)
    print("Note added.")


def handle_find_note(manager: AssistantManager) -> None:
    """Handle note search."""
    keyword = ask_input("Enter keyword or tag")
    results = manager.find_notes(keyword)
    if not results:
        print("Nothing found.")
        return

    for note in results:
        tags_text = ", ".join(note.tags) if note.tags else "-"
        print(f"{note.title or '(no title)'} | {note.text} | tags: {tags_text}")


def handle_edit_note(manager: AssistantManager) -> None:
    """Handle note edit."""
    title = ask_input("Note title")
    print("Leave field empty if you do not want to change it.")
    new_text = ask_input("New text")
    new_tags = ask_input("New tags")
    manager.edit_note(title, new_text, new_tags)
    print("Note updated.")


def handle_delete_note(manager: AssistantManager) -> None:
    """Handle note deletion."""
    title = ask_input("Note title")
    manager.delete_note(title)
    print("Note deleted.")


COMMANDS = {
    "help": lambda manager: print(HELP_TEXT),
    "add-contact": handle_add_contact,
    "show-contacts": print_contacts,
    "find-contact": handle_find_contact,
    "edit-contact": handle_edit_contact,
    "delete-contact": handle_delete_contact,
    "birthdays": handle_birthdays,
    "add-note": handle_add_note,
    "show-notes": print_notes,
    "find-note": handle_find_note,
    "edit-note": handle_edit_note,
    "delete-note": handle_delete_note,
}


def main() -> None:
    """Run the command loop."""
    manager = AssistantManager()
    print("Welcome to Personal Assistant!")
    print("Type 'help' to see commands.")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "exit":
            print("Goodbye!")
            break

        if not command:
            print("Please enter a command.")
            continue

        handler = COMMANDS.get(command)
        if handler is None:
            print("Unknown command. Type 'help' to see commands.")
            continue

        try:
            handler(manager)
        except ValueError as error:
            print(f"Error: {error}")
        except Exception:
            print("Unexpected error. Please try again.")


if __name__ == "__main__":
    main()
