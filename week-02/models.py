from dataclasses import dataclass


@dataclass
class Note:
    id: int
    text: str
    pinned: bool = False

    @classmethod
    def from_dict(cls, data: dict) -> "Note":
        return cls(id=data["id"], text=data["text"], pinned=data.get("pinned", False))

    def to_dict(self) -> dict:
        return {"id": self.id, "text": self.text, "pinned": self.pinned}

    @property
    def preview(self) -> str:
        if len(self.text) > 20:
            return f"{self.text[:20]}..."

        return self.text
