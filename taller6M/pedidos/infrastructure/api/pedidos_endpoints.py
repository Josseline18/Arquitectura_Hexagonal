from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class PedidoCreate(BaseModel):
    descripcion: str
    items: List[str]
    total: float


@router.get("/pedidos/{pedido_id}")
async def obtener_pedido(pedido_id: int):
    """
    GET - Consulta un pedido por ID
    Endpoint: http://127.0.0.1:8000/pedidos/{pedido_id}
    """
    return {
        "mensaje": f"Consultando la receta {pedido_id}",
        "equipo_base": [
            "Sartén de teflón",
            "Cuchillo de chef",
            "Espátula"
        ]
    }


@router.post("/pedidos")
async def crear_pedido(pedido: PedidoCreate):
    """
    POST - Crea un nuevo pedido
    Endpoint: http://127.0.0.1:8000/pedidos
    Body: {"descripcion": "Mi pedido", "items": ["item1", "item2"], "total": 100.0}
    """
    return {
        "mensaje": "Pedido creado exitosamente",
        "datos": {
            "descripcion": pedido.descripcion,
            "items": pedido.items,
            "total": pedido.total
        },
        "equipo_base": [
            "Validador de pedidos",
            "Sistema de facturación",
            "Notificador de clientes"
        ]
    }
