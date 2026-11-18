CMD_ADD = "add"
CMD_LIST = "list"
CMD_EXIT = "exit"
notes = []


def add_note(note_text):
    note_text = note_text.strip()
    if not note_text:
        print("Invalid note text.")
        return
    notes.append({"id": get_next_id(), "text": note_text})
    print("Added note.")


def get_next_id():
    return len(notes) + 1


def list_notes():
    if not notes:
        print("No notes yet.")
    for note in notes:
        print(f"{note['id']}: {note['text']}")


def main():
    while True:
        command = input("Command (add/list/exit): ")
        command = command.strip().lower()       
        if command == CMD_ADD:
            note_text = input("Note text: ")
            add_note(note_text)
        elif command == CMD_LIST:
            list_notes()
        elif command == CMD_EXIT:
            print("Goodbye!")
            break
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()