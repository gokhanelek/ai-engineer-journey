import json

NOTES_FILE = "notes.json"

def load_json(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return data


def save_json(data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def add_note(note, notes=None):
    if notes is None:
        notes = load_json(NOTES_FILE)
    notes.append(note)
    save_json(notes, NOTES_FILE)

def delete_note(note_id, notes=None):
    if notes is None:
        notes = load_json(NOTES_FILE)
    if 0 <= note_id < len(notes):
        deleted_note = notes.pop(note_id)
        save_json(notes, NOTES_FILE)
        print(f"Deleted note: {deleted_note}")
        return deleted_note
    else:
        print("Note not found.")
        return None
    

def safe_int(value, default=0):
    try:
        return int(value)
    except ValueError:
        return default

def main():
    notes = load_json(NOTES_FILE)

    while True:
        print("\nNotes CLI")
        print("1. View notes")
        print("2. Add note")
        print("3. Delete note")
        print("4. Exit")

        choice = input("Choose an option: ")
        
        if choice == '1':
            if not notes:
                print("No notes available.")
            else:
                for idx, note in enumerate(notes, start=1):
                    print(f"{idx}. {note}")
        elif choice == '2':
            new_note = input("Enter your note: ")
            add_note(new_note, notes)
            print("Note added.")
        elif choice == '3':
            if not notes:
                print("No notes available to delete.")
            else:
                delete_id = input("Enter the note number to delete: ")
                delete_index =  safe_int(delete_id, 0) - 1
                delete_note(delete_index - 1, notes)
        elif choice == '4':
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()