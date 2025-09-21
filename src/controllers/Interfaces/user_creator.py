from abc import ABC, abstractmethod

@abstractmethod
class UserCreatorInterface(ABC):
    def insert_new_user(self, person_name: str, age: int, height: float) -> dict:
        pass