"""Validation helpers for contact and note fields."""

from __future__ import annotations

import re
from datetime import datetime


EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_PATTERN = re.compile(r"^\+?\d{10,15}$")


def validate_name(name: str) -> str:
    """Validate contact name."""
    value = name.strip()
    if not value:
        raise ValueError("Name cannot be empty.")
    return value


def validate_phone(phone: str) -> str:
    """Validate phone number."""
    value = phone.strip()
    if not PHONE_PATTERN.match(value):
        raise ValueError("Phone must have 10 to 15 digits and may start with '+'.")
    return value


def validate_email(email: str) -> str:
    """Validate email address."""
    value = email.strip()
    if not value:
        return ""
    if not EMAIL_PATTERN.match(value):
        raise ValueError("Invalid email format.")
    return value


def validate_birthday(birthday: str) -> str:
    """Validate birthday string in YYYY-MM-DD format."""
    value = birthday.strip()
    if not value:
        return ""
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as error:
        raise ValueError("Birthday must be in YYYY-MM-DD format.") from error
    return value


def validate_address(address: str) -> str:
    """Validate address field."""
    return address.strip()


def validate_note_text(text: str) -> str:
    """Validate note body."""
    value = text.strip()
    if not value:
        raise ValueError("Note text cannot be empty.")
    return value


def normalize_tags(tags: str) -> list[str]:
    """Convert comma-separated tags into a clean list."""
    if not tags.strip():
        return []
    return [tag.strip().lower() for tag in tags.split(",") if tag.strip()]
