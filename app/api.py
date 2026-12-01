import asyncio
import time
from pathlib import Path

from config import settings
from fastapi import FastAPI, HTTPException, status
from models import Note, NoteCreate, NoteOut
from notes import add_note
from storage import load_json, save_json

app = FastAPI(title="Notes API")

NOTES_FILE = Path(__file__).parent.parent / settings.notes_file


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/notes")
def get_notes() -> list[Note]:
    notes = load_json(NOTES_FILE)
    return notes


@app.post("/notes", response_model=NoteOut, status_code=201)
def create_note(payload: NoteCreate):
    notes = load_json(NOTES_FILE)
    note = add_note(notes, payload.text)
    save_json(notes, NOTES_FILE)
    return note


@app.get("/notes/{note_id}")
def get_note(note_id: int) -> Note:
    notes = load_json(NOTES_FILE)
    first_even = next((n for n in notes if n["id"] == note_id), None)
    if first_even is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    return Note.model_validate(first_even)


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int) -> None:
    notes = load_json(NOTES_FILE)
    first_even = next((n for n in notes if n["id"] == note_id), None)
    if first_even is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    notes.remove(first_even)
    save_json(notes, NOTES_FILE)


@app.get("/ping")
async def ping() -> dict:
    return {"pong": True}


@app.get("/slow-blocking")
async def slow_blocking() -> None:
    time.sleep(5)


@app.get("/slow-async")
async def slow_async() -> None:
    await asyncio.sleep(5)


@app.get("/slow-sync")
def slow_sync() -> None:
    time.sleep(5)
