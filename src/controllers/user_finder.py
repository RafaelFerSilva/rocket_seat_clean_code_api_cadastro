from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface
from src.errors.error_types.http_not_found import HttpNotFoundError
from .interfaces.user_finder import UserFinderInterface

class UserFinder(UserFinderInterface):
    def __init__(self, user_repository: UsersRepositoryInterface):
        self.__user_repository = user_repository

    def find_by_person_name(self, person_name: str) -> dict:
        selected_users = self.__select_and_validate_user(person_name)
        return self.__format_response(selected_users)

    def __select_and_validate_user(self, person_name: str) -> list:
        selected_users = self.__user_repository.select_user(person_name)
        if (not selected_users or len(selected_users) == 0):
            raise HttpNotFoundError("No users found for the given person name.")

        return selected_users

    def __format_response(self, selected_users: list) -> dict:
        formated_users = []
        for user in selected_users:
            formated_users.append({
                    "id": user.id,
                    "person_name": user.person_name, 
                    "age": user.age
                })

        return {
            "type": "Users",
            "count": len(formated_users),
            "attributes": formated_users
        }
