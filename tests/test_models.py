import pytest
from pydantic import ValidationError

from models import Note


def test_round_trip_preserves_all_fields():
    note = Note(id=1, text="gokhan", pinned=True)
    assert Note.model_validate(note.model_dump()) == note


def test_model_validate_without_pinned_defaults_to_false():
    note = Note.model_validate({"id": 1, "text": "Neslihan"})
    assert not note.pinned


def test_preview_truncates_long_text():
    note = Note(id=1, text="a" * 50)
    assert note.preview == "a" * 20 + "..."


def test_preview_keeps_short_text():
    note = Note(id=1, text="Beşiktaş")
    assert note.preview == "Beşiktaş"


def test_preview_keeps_exactly_twenty_chars():
    note = Note(id=1, text="asdfghjklşizxcvbnmöç")
    assert note.preview == "asdfghjklşizxcvbnmöç"


def test_rejects_unparseable_values():
    with pytest.raises(ValidationError):
        Note(id="abc", text=12345)
