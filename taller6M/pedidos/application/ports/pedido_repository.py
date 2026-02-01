from abc import ABC, abstractmethod
from typing import Optional
from pedidos.domain.pedido_entidad import Pedido


class PedidoRepository(ABC):
    @abstractmethod
    def save(self, pedido: Pedido) -> Pedido:
        """Guarda un nuevo pedido"""
        pass

    @abstractmethod
    def find_by_id(self, pedido_id: int) -> Optional[Pedido]:
        """Busca un pedido por ID"""
        pass
