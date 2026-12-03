from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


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
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(gt=0)
    text: str = Field(min_length=1, max_length=500)


class Address(BaseModel):
    street: str = Field(min_length=1, max_length=500)
    suite: str = Field(min_length=1, max_length=500)
    city: str = Field(min_length=1, max_length=500)
    zipcode: str = Field(min_length=1, max_length=500)


class Company(BaseModel):
    name: str
    catchPhrase: str
    bs: str


class UserResponse(BaseModel):
    id: int
    name: str
    username: str
    email: str
    phone: str | None = None
    website: str | None = None
    address: dict | None = None
    company: dict | None = None

    class Config:
        extra = "ignore"
