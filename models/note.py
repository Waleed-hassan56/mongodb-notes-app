from pydantic import BaseModel

class NoteModel(BaseModel):
    title: str
    desc : str
    important: bool = None