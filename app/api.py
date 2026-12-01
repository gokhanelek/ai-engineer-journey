import asyncio
import time
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from config import settings
from external import fetch_user
from fastapi import FastAPI, HTTPException, Request, status
from models import Note, NoteCreate, NoteOut
from notes import add_note
from storage import load_json, save_json


@asynccontextmanager
async def lifespan(app: FastAPI):
    # açılış: yield'den önce
    app.state.http_client = httpx.AsyncClient(timeout=0.001)
    yield
    # kapanış: yield'den sonra
    await app.state.http_client.aclose()


app = FastAPI(title="Notes API", lifespan=lifespan)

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


@app.get("/users/{user_id}")
async def get_user(user_id: int, request: Request) -> dict:
    client: httpx.AsyncClient = request.app.state.http_client
    try:
        user = await fetch_user(client, user_id)
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == status.HTTP_404_NOT_FOUND:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND) from exc
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=status.HTTP_504_GATEWAY_TIMEOUT) from exc
    except httpx.RequestError as exc:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY) from exc
    return user
