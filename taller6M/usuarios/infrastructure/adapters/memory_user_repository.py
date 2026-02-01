from typing import Optional, Dict
from usuarios.application.ports.user_repository import UserRepository
from usuarios.domain.user_entidad import User


class MemoryUserRepository(UserRepository):
    def __init__(self):
        self._users: Dict[int, User] = {}
        self._next_id: int = 1

    def save(self, user: User) -> User:
        """Guarda un nuevo usuario en memoria"""
        user.id = self._next_id
        self._users[self._next_id] = user
        self._next_id += 1
        return user

    def find_by_id(self, user_id: int) -> Optional[User]:
        """Busca un usuario por ID"""
        return self._users.get(user_id)
