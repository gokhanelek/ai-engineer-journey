import asyncio
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

import httpx
from config import settings
from db.models import Base, NoteRow
from db.repository import create_note, delete_note, list_notes
from db.session import engine, get_session
from external import fetch_user
from fastapi import Depends, FastAPI, HTTPException, Request, status
from models import Note, NoteCreate, NoteOut
from sqlalchemy.ext.asyncio import AsyncSession


@asynccontextmanager
async def lifespan(app: FastAPI):
    # açılış: yield'den önce
    app.state.http_client = httpx.AsyncClient(timeout=settings.timeout)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # kapanış: yield'den sonra
    await engine.dispose()
    await app.state.http_client.aclose()


app = FastAPI(title="Notes API", lifespan=lifespan)

NOTES_FILE = Path(__file__).parent.parent / settings.notes_file


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/notes", response_model=list[NoteOut])
async def get_notes(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> list[NoteRow]:
    return await list_notes(session)


@app.post("/notes", response_model=NoteOut, status_code=201)
async def add_note(
    session: Annotated[AsyncSession, Depends(get_session)], payload: NoteCreate
):
    note = await create_note(session, payload.text)
    return note


@app.get("/notes/{note_id}")
async def get_note(
    session: Annotated[AsyncSession, Depends(get_session)], note_id: int
) -> Note:
    result = await get_note(session, note_id)
    return Note.model_validate(result)


@app.delete("/notes/{note_id}", status_code=204)
async def remove_note(
    session: Annotated[AsyncSession, Depends(get_session)], note_id: int
) -> None:
    rowcount = await delete_note(session, note_id)

    if rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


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
