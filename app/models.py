from pydantic import BaseModel, Field


class Note(BaseModel):
    id: int = Field(gt=0)
    text: str = Field(min_length=1, max_length=500)
    pinned: bool = False

    @property
    def preview(self) -> str:
        if len(self.text) > 20:
            return f"{self.text[:20]}..."

        return self.text


class NoteCreate(BaseModel):
    text: str = Field(min_length=1, max_length=500)


class NoteOut(BaseModel):
    id: int = Field(gt=0)
    text: str = Field(min_length=1, max_length=500)
