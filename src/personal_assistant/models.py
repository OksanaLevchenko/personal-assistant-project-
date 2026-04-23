"""Models for contacts and notes."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime

from personal_assistant.validators import (
    normalize_tags,
    validate_address,
    validate_birthday,
    validate_email,
    validate_name,
    validate_note_text,
    validate_phone,
)


@dataclass
class Record:
    """Base record class."""

    def to_dict(self) -> dict:
        """Convert record to dictionary."""
        raise NotImplementedError


@dataclass
class Contact(Record):
    """Contact record."""

    name: str
    phone: str
    email: str = ""
    birthday: str = ""
    address: str = ""

    def __post_init__(self) -> None:
        self.name = validate_name(self.name)
        self.phone = validate_phone(self.phone)
        self.email = validate_email(self.email)
        self.birthday = validate_birthday(self.birthday)
        self.address = validate_address(self.address)

    def to_dict(self) -> dict:
        """Serialize contact."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "birthday": self.birthday,
            "address": self.address,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Contact":
        """Create contact from dictionary."""
        return cls(
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            birthday=data.get("birthday", ""),
            address=data.get("address", ""),
        )

    def birthday_in_days(self, days: int) -> bool:
        """Check whether birthday is within the next N days."""
        if not self.birthday:
            return False

        today = date.today()
        birth_date = datetime.strptime(self.birthday, "%Y-%m-%d").date()
        next_birthday = birth_date.replace(year=today.year)

        if next_birthday < today:
            next_birthday = next_birthday.replace(year=today.year + 1)

        delta = (next_birthday - today).days
        return 0 <= delta <= days


@dataclass
class Note(Record):
    """Note record."""

    title: str
    text: str
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.title = self.title.strip()
        self.text = validate_note_text(self.text)
        if isinstance(self.tags, str):
            self.tags = normalize_tags(self.tags)
        else:
            self.tags = [tag.strip().lower() for tag in self.tags if tag.strip()]

    def to_dict(self) -> dict:
        """Serialize note."""
        return {
            "title": self.title,
            "text": self.text,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Note":
        """Create note from dictionary."""
        return cls(
            title=data.get("title", ""),
            text=data.get("text", ""),
            tags=data.get("tags", []),
        )
