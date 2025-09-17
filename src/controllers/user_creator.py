from src.models.repositories.interfaces.users_repository import UsersRepositoryInterfaces


class UserCreator:
    def __init__(self, users_repository: UsersRepositoryInterfaces):  # Inversão da dependência - D SOLID
        self.__users_repo = users_repository
        