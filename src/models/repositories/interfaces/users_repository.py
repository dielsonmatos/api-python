from src.models.entities.users import Users

class UsersRepositoryInterfaces:

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        pass
    def select_user(self, person_name: str) -> list[Users]:
        pass
    