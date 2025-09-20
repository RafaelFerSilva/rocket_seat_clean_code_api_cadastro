from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface
from src.models.entities.users import Users
from src.errors.error_types.http_bad_request import HttpBadRequest
from .interfaces.user_creator import UserCreatorInterface

class UserCreator(UserCreatorInterface):
    def __init__(self, user_repository: UsersRepositoryInterface):
        self.__user_repository = user_repository

    def insert_new_user(self, person_name: str, age: int, height: float) -> dict:
        self.__check_if_user_exists(person_name)
        self.__create_new_user(person_name, age, height)
        return self.__format__response()

    def __check_if_user_exists(self, person_name: str) -> None:
        select_users = self.__user_repository.select_user(person_name)
        if(not select_users or len(select_users) == 0):
            return

        raise HttpBadRequest("User already exists")

    def __create_new_user(self, person_name: str, age: int, height: float) -> None:
        self.__user_repository.insert_user(person_name, age, height)

    def __format__response(self) -> dict:
        return {
            "type": "Users",
            "count": 1,
            "message": "User registered successfully"
        }

    def select_user(self, person_name: str) -> list[Users]:
        return self.__user_repository.select_user(person_name)
