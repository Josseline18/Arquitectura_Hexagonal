from typing import Optional
from usuarios.domain.user_entidad import User
from usuarios.application.ports.user_repository import UserRepository


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def crear_usuario(self, user: User) -> User:
        """Crea un nuevo usuario"""
        return self.user_repository.save(user)

    def obtener_usuario(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por ID"""
        return self.user_repository.find_by_id(user_id)
