from pathlib import Path

from fastapi import FastAPI, HTTPException, status
from models import Note, NoteCreate
from notes import add_note
from storage import load_json, save_json

app = FastAPI(title="Notes API")

NOTES_FILE = Path(__file__).parent.parent / "notes.json"


def find_note(notes: list[dict], note_id: int) -> dict:
    """Return the note with the given id, or raise 404 if it does not exist."""
    note = next((n for n in notes if n["id"] == note_id), None)
    if note is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return note


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/notes")
def get_notes() -> list[Note]:
    return load_json(NOTES_FILE)


@app.post("/notes", status_code=201)
def create_note(payload: NoteCreate) -> Note:
    notes = load_json(NOTES_FILE)
    note = add_note(notes, payload.text)
    save_json(notes, NOTES_FILE)
    return Note.model_validate(note)


@app.get("/notes/{note_id}")
def get_note(note_id: int) -> Note:
    notes = load_json(NOTES_FILE)
    return Note.model_validate(find_note(notes, note_id))


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int) -> None:
    notes = load_json(NOTES_FILE)
    notes.remove(find_note(notes, note_id))
    save_json(notes, NOTES_FILE)

