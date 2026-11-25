def get_next_id(notes: list[dict]) -> int:
    if not notes:
        return 1
    list_ids = [note["id"] for note in notes]
    return max(list_ids) + 1


def add_note(notes: list[dict], note_text: str) -> dict | None:
    note_text = note_text.strip()
    if not note_text:
        return None
    note = {"id": get_next_id(notes), "text": note_text}
    notes.append(note)
    return note


def delete_note(note_id: int, notes: list[dict]) -> dict | None:
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return note
    return None


def safe_int(value: str | int, default: int = 0) -> int:
    try:
        return int(value)
    except ValueError:
        return default


def search_notes(notes: list[dict], term: str) -> list[dict]:
    term = term.lower()
    return [note for note in notes if term in note["text"].lower()]


def sort_notes(notes: list[dict], by: str = "id") -> list[dict]:
    key_functions = {
        "id": lambda n: n["id"],
        "text": lambda n: n["text"].lower(),
        "length": lambda n: len(n["text"]),
    }

    key = key_functions.get(by, key_functions["id"])
    return sorted(notes, key=key)


def note_stats(notes: list[dict]) -> dict:
    if not notes:
        return {"count": 0, "longest": None, "average_length": 0.0}

    lengths = [len(note["text"]) for note in notes]
    average = sum(lengths) / len(lengths)

    return {
        "count": len(notes),
        "longest": max(notes, key=lambda n: len(n["text"])),
        "average_length": average,
    }


def format_note(note: dict) -> str:
    return f"{note['id']:>5} | {note['text']}"


def get_note(id: int, notes: list[dict]) -> dict:
    return [note for note in notes if note["id"] == id]
