from pydantic import BaseModel, EmailStr
from typing import Optional

class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str
    
def UserEntity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "username": item.get("username", ""),
        "email": item.get("email", ""),
    }
    