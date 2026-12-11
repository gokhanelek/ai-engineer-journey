from typing import cast

from db.models import NoteRow
from sqlalchemy import delete, select
from sqlalchemy.engine import CursorResult
from sqlalchemy.ext.asyncio import AsyncSession


async def create_note(session: AsyncSession, text: str) -> NoteRow:
    row = NoteRow(text=text)
    session.add(row)
    await session.commit()
    return row


async def list_notes(session: AsyncSession) -> list[NoteRow]:
    result = await session.execute(select(NoteRow).order_by(NoteRow.id))
    return list(result.scalars().all())


async def get_note(session: AsyncSession, note_id: int) -> NoteRow | None:
    result = await session.execute(select(NoteRow).where(NoteRow.id == note_id))
    return result.scalar_one_or_none()


async def delete_note(session: AsyncSession, note_id: int) -> int:
    note = delete(NoteRow).where(NoteRow.id == note_id)
    result = await session.execute(note)
    await session.commit()
    return cast(CursorResult, result).rowcount