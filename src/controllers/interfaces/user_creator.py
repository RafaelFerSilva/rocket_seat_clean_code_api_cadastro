from abc import ABC, abstractmethod
from src.models.entities.users import Users

class UserCreatorInterface(ABC):
    @abstractmethod
    def insert_new_user(self, person_name: str, age: int, height: float) -> dict:
        pass

    @abstractmethod
    def select_user(self, person_name: str) -> list[Users]:
        pass
