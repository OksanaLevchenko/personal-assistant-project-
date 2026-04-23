"""JSON storage for the personal assistant."""

from __future__ import annotations

import json
from pathlib import Path


class JsonStorage:
    """Save and load contacts and notes from JSON files."""

    def __init__(self, base_dir: Path | None = None) -> None:
        self.base_dir = base_dir or (Path.home() / ".personal_assistant")
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.contacts_file = self.base_dir / "contacts.json"
        self.notes_file = self.base_dir / "notes.json"

    def load_data(self, file_path: Path) -> list[dict]:
        """Load list data from JSON file."""
        if not file_path.exists():
            return []

        try:
            with file_path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    def save_data(self, file_path: Path, data: list[dict]) -> None:
        """Save list data to JSON file."""
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
