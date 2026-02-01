from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class Pedido(BaseModel):
    id: Optional[int] = None
    usuario_id: int
    descripcion: str
    items: List[str]
    total: float
    estado: str = "pendiente"  # pendiente, procesando, completado
    fecha_creacion: Optional[datetime] = None

    class Config:
        from_attributes = True
