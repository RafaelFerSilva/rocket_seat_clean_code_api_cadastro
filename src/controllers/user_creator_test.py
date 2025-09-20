import pytest
from src.models.entities.users import Users
from src.errors.error_types.http_bad_request import HttpBadRequest
from .user_creator import UserCreator

class UserRepositoryMock: 
    def __init__(self):
        self.users = []

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        self.users.append({"person_name": person_name, "age": age, "height": height})

    def select_user(self, person_name: str) -> list[Users]:
        return [user for user in self.users if user["person_name"] == person_name]

def test_insert_new_user():
    user_repository = UserRepositoryMock()
    user_creator = UserCreator(user_repository)
    assert user_creator.insert_new_user("John Doe", 30, 5.9) == \
        {"type": "Users", "count": 1, "message": "User registered successfully"}
    assert user_creator.select_user("John Doe") == \
        [{"person_name": "John Doe", "age": 30, "height": 5.9}]

def test_user_registered_return_error():
    user_repository = UserRepositoryMock()
    user_creator = UserCreator(user_repository)
    user_creator.insert_new_user("Jane Doe", 25, 5.5)

    with pytest.raises(HttpBadRequest, match="User already exists") as exc_info:
        assert user_creator.insert_new_user("Jane Doe", 25, 5.5)

    assert str(exc_info.value) == "User already exists"
