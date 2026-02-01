from pydantic import BaseModel, EmailStr
from typing import Optional


class User(BaseModel):
    id: Optional[int] = None
    nombre: str
    email: EmailStr
    activo: bool = True

    class Config:
        from_attributes = True
