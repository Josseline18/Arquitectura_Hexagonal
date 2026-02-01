from typing import Optional
from pedidos.domain.pedido_entidad import Pedido
from pedidos.application.ports.pedido_repository import PedidoRepository
from datetime import datetime


class PedidoService:
    def __init__(self, pedido_repository: PedidoRepository):
        self.pedido_repository = pedido_repository

    def crear_pedido(self, pedido: Pedido) -> Pedido:
        """Crea un nuevo pedido"""
        pedido.fecha_creacion = datetime.now()
        return self.pedido_repository.save(pedido)

    def obtener_pedido(self, pedido_id: int) -> Optional[Pedido]:
        """Obtiene un pedido por ID"""
        return self.pedido_repository.find_by_id(pedido_id)
