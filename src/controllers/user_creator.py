from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface
from src.models.entities.users import Users

class UserCreator:
    def __init__(self, user_repository: UsersRepositoryInterface):
        self.__user_repository = user_repository

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        user_data = {"name": person_name, "age": age, "height": height}
        return self.__user_repository.add_user(user_data)

    def select_user(self, person_name: str) -> list[Users]:
        return self.__user_repository.select_user(person_name)

