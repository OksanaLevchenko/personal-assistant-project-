"""Business logic for contacts and notes."""

from __future__ import annotations

from personal_assistant.models import Contact, Note
from personal_assistant.storage.json_storage import JsonStorage


class AssistantManager:
    """Main manager that works with contacts, notes, and storage."""

    def __init__(self, storage: JsonStorage | None = None) -> None:
        self.storage = storage or JsonStorage()
        self.contacts: list[Contact] = []
        self.notes: list[Note] = []
        self.load()

    def load(self) -> None:
        """Load contacts and notes from storage."""
        contacts_data = self.storage.load_data(self.storage.contacts_file)
        notes_data = self.storage.load_data(self.storage.notes_file)
        self.contacts = [Contact.from_dict(item) for item in contacts_data]
        self.notes = [Note.from_dict(item) for item in notes_data]

    def save(self) -> None:
        """Save contacts and notes to storage."""
        self.storage.save_data(
            self.storage.contacts_file,
            [contact.to_dict() for contact in self.contacts],
        )
        self.storage.save_data(
            self.storage.notes_file,
            [note.to_dict() for note in self.notes],
        )

    def add_contact(
        self,
        name: str,
        phone: str,
        email: str = "",
        birthday: str = "",
        address: str = "",
    ) -> Contact:
        """Add a new contact."""
        if self.get_contact_by_name(name):
            raise ValueError("Contact with this name already exists.")
        contact = Contact(name, phone, email, birthday, address)
        self.contacts.append(contact)
        self.save()
        return contact

    def get_contact_by_name(self, name: str) -> Contact | None:
        """Find contact by name."""
        search_name = name.strip().lower()
        for contact in self.contacts:
            if contact.name.lower() == search_name:
                return contact
        return None

    def find_contacts(self, keyword: str) -> list[Contact]:
        """Search contacts by name or phone."""
        value = keyword.strip().lower()
        return [
            contact
            for contact in self.contacts
            if value in contact.name.lower() or value in contact.phone.lower()
        ]

    def edit_contact(
        self,
        name: str,
        phone: str | None = None,
        email: str | None = None,
        birthday: str | None = None,
        address: str | None = None,
    ) -> Contact:
        """Edit existing contact."""
        contact = self.get_contact_by_name(name)
        if not contact:
            raise ValueError("Contact not found.")

        updated = Contact(
            name=contact.name,
            phone=phone if phone is not None and phone != "" else contact.phone,
            email=email if email is not None else contact.email,
            birthday=birthday if birthday is not None else contact.birthday,
            address=address if address is not None else contact.address,
        )

        index = self.contacts.index(contact)
        self.contacts[index] = updated
        self.save()
        return updated

    def delete_contact(self, name: str) -> None:
        """Delete contact by name."""
        contact = self.get_contact_by_name(name)
        if not contact:
            raise ValueError("Contact not found.")
        self.contacts.remove(contact)
        self.save()

    def upcoming_birthdays(self, days: int) -> list[Contact]:
        """Return contacts with birthdays in the next N days."""
        return [contact for contact in self.contacts if contact.birthday_in_days(days)]

    def add_note(self, title: str, text: str, tags: str = "") -> Note:
        """Add a new note."""
        note = Note(title=title, text=text, tags=tags)
        self.notes.append(note)
        self.save()
        return note

    def find_notes(self, keyword: str) -> list[Note]:
        """Search notes by text, title, or tag."""
        value = keyword.strip().lower()
        found_notes = []
        for note in self.notes:
            if (
                value in note.title.lower()
                or value in note.text.lower()
                or value in note.tags
            ):
                found_notes.append(note)
        return found_notes

    def get_note_by_title(self, title: str) -> Note | None:
        """Find note by title."""
        search_title = title.strip().lower()
        for note in self.notes:
            if note.title.lower() == search_title:
                return note
        return None

    def edit_note(self, title: str, new_text: str | None = None, new_tags: str | None = None) -> Note:
        """Edit note by title."""
        note = self.get_note_by_title(title)
        if not note:
            raise ValueError("Note not found.")

        if new_text is not None and new_text != "":
            note.text = new_text.strip()
            if not note.text:
                raise ValueError("Note text cannot be empty.")

        if new_tags is not None:
            note.tags = [tag.strip().lower() for tag in new_tags.split(",") if tag.strip()]

        self.save()
        return note

    def delete_note(self, title: str) -> None:
        """Delete note by title."""
        note = self.get_note_by_title(title)
        if not note:
            raise ValueError("Note not found.")
        self.notes.remove(note)
        self.save()
