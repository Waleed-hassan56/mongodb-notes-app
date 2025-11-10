from pydantic import BaseModel
from typing import Optional


class NoteSchema(BaseModel):
    title: str
    desc: str
    important: Optional[bool] = False


def NoteEntity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "title": item.get("title", ""),
        "desc": item.get("desc", ""),
        "important": item.get("important", False),
    }


def NotesEntity(items) -> list:
    return [NoteEntity(item) for item in items]
