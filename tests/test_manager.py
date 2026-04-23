from pathlib import Path

from personal_assistant.manager import AssistantManager
from personal_assistant.storage.json_storage import JsonStorage


def build_manager(tmp_path: Path) -> AssistantManager:
    storage = JsonStorage(base_dir=tmp_path)
    return AssistantManager(storage=storage)


def test_add_contact(tmp_path: Path) -> None:
    manager = build_manager(tmp_path)
    contact = manager.add_contact("Anna", "+380991112233", "anna@gmail.com", "2000-05-14", "Kyiv")

    assert contact.name == "Anna"
    assert len(manager.contacts) == 1
    assert manager.storage.contacts_file.exists()


def test_find_contact(tmp_path: Path) -> None:
    manager = build_manager(tmp_path)
    manager.add_contact("Anna", "+380991112233")

    result = manager.find_contacts("Anna")

    assert len(result) == 1
    assert result[0].phone == "+380991112233"


def test_add_note(tmp_path: Path) -> None:
    manager = build_manager(tmp_path)
    note = manager.add_note("Work", "Finish homework", "study,python")

    assert note.text == "Finish homework"
    assert "python" in note.tags
    assert len(manager.notes) == 1


def test_delete_contact(tmp_path: Path) -> None:
    manager = build_manager(tmp_path)
    manager.add_contact("Anna", "+380991112233")
    manager.delete_contact("Anna")

    assert len(manager.contacts) == 0


def test_delete_note(tmp_path: Path) -> None:
    manager = build_manager(tmp_path)
    manager.add_note("Work", "Finish homework", "study")
    manager.delete_note("Work")

    assert len(manager.notes) == 0
