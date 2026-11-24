from notes import (
    add_note,
    delete_note,
    note_stats,
    safe_int,
    search_notes,
    sort_notes,
)
from storage import load_json, save_json

NOTES_FILE = "notes.json"


def view_notes(notes: list[dict]) -> None:
    if not notes:
        print("Notes not yet")
        return

    for idx, note in enumerate(notes, start=1):
        print(f"{idx}. {note}")


def add_note_command(notes: list[dict]) -> None:
    text = input("Note text: ")
    added_notes = add_note(notes, text)
    if added_notes is None:
        print("Note text cannot be empty")
        return
    save_json(added_notes, NOTES_FILE)


def delete_note_command(notes: list[dict]) -> None:
    if not notes:
        print("No notes available to delete.")
        return

    delete_id = input("Enter the note number to delete: ")
    delete_index = safe_int(delete_id)
    deleted = delete_note(delete_index, notes)
    print(f"Deleted: {deleted['text']}" if deleted else "Note not found.")


def search_notes_command(notes: list[dict]) -> None:
    term = input("Enter your term: ")
    result = search_notes(notes, term)
    print(f"Search result: {result}")


def sort_notes_command(notes: list[dict]) -> None:
    by = input("Enter your by(id, text, length): ")
    sorting_notes = sort_notes(notes, by)
    print(f"Sort list {sorting_notes}")


def stats_command(notes: list[dict]) -> None:
    note_stats(notes)


COMMANDS = {
    "1": ("View notes", view_notes),
    "2": ("Add note", add_note_command),
    "3": ("Delete note", delete_note_command),
    "4": ("Search notes", search_notes_command),
    "5": ("Sort notes", sort_notes_command),
    "6": ("Stats", stats_command),
}


def main():
    notes = load_json(NOTES_FILE)
    while True:
        print("\nNotes CLI")
        for key, (label, _) in COMMANDS.items():
            print(f"{key}. {label}")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            break
        entry = COMMANDS.get(choice)
        if entry is None:
            print("Invalid option.")
            continue
        _, command = entry
        command(notes)


if __name__ == "__main__":
    main()
