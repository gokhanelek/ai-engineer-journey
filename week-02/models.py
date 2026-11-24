from pydantic import BaseModel


class Note(BaseModel):
    id: int
    text: str
    pinned: bool = False

    @property
    def preview(self) -> str:
        if len(self.text) > 20:
            return f"{self.text[:20]}..."

        return self.text
