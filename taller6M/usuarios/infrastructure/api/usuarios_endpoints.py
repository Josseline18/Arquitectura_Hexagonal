from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class UsuarioCreate(BaseModel):
    nombre: str
    email: str


@router.get("/usuarios/{user_id}")
async def obtener_usuario(user_id: int):
    """
    GET - Consulta un usuario por ID
    Endpoint: http://127.0.0.1:8000/usuarios/{user_id}
    """
    return {
        "mensaje": f"Consultando la receta {user_id}",
        "equipo_base": [
            "Sartén de teflón",
            "Cuchillo de chef",
            "Espátula"
        ]
    }


@router.post("/usuarios")
async def crear_usuario(usuario: UsuarioCreate):
    """
    POST - Crea un nuevo usuario
    Endpoint: http://127.0.0.1:8000/usuarios
    Body: {"nombre": "Juan", "email": "juan@example.com"}
    """
    return {
        "mensaje": "Usuario creado exitosamente",
        "datos": {
            "nombre": usuario.nombre,
            "email": usuario.email
        },
        "equipo_base": [
            "Validador de emails",
            "Gestor de usuarios",
            "API REST"
        ]
    }
