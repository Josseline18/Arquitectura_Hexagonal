from typing import Optional, Dict
from pedidos.application.ports.pedido_repository import PedidoRepository
from pedidos.domain.pedido_entidad import Pedido


class MemoryPedidoRepository(PedidoRepository):
    def __init__(self):
        self._pedidos: Dict[int, Pedido] = {}
        self._next_id: int = 1

    def save(self, pedido: Pedido) -> Pedido:
        """Guarda un nuevo pedido en memoria"""
        pedido.id = self._next_id
        self._pedidos[self._next_id] = pedido
        self._next_id += 1
        return pedido

    def find_by_id(self, pedido_id: int) -> Optional[Pedido]:
        """Busca un pedido por ID"""
        return self._pedidos.get(pedido_id)
