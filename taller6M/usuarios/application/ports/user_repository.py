from abc import ABC, abstractmethod
from typing import Optional
from usuarios.domain.user_entidad import User


class UserRepository(ABC):
    @abstractmethod
    def save(self, user: User) -> User:
        """Guarda un nuevo usuario"""
        pass

    @abstractmethod
    def find_by_id(self, user_id: int) -> Optional[User]:
        """Busca un usuario por ID"""
        pass
