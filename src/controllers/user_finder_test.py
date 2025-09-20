import pytest
from src.models.entities.users import Users
from src.errors.error_types.http_not_found import HttpNotFoundError
from .user_finder import UserFinder


class UserRepositoryMock:
    def __init__(self):
        pass

    def select_user(self, person_name: str) -> list[Users]:
        return [Users(id=1, person_name=person_name, age=30, height=5.9)]

class UserRepositoryMockError:
    def __init__(self):
        self.select_user_att = {}

    def select_user(self, person_name: str) -> list[Users]:
        self.select_user_att["person_name"] = person_name
        return []

def test_find_by_person_name():
    user_repository = UserRepositoryMock()

    person_id = 1
    person_name = "John Doe"
    age = 30

    user_finder = UserFinder(user_repository)

    assert user_finder.find_by_person_name(person_name) == \
        {
            "type": "Users", 
            "count": 1, 
            "attributes": [{"id": person_id, "person_name": person_name, "age": age}]
        }

def test_user_not_find_error():
    user_repository = UserRepositoryMockError()
    user_finder = UserFinder(user_repository)

    with pytest.raises(HttpNotFoundError, match="No users found for the given person name.") as exc_info:
        assert user_finder.find_by_person_name("Nonexistent User")

    assert str(exc_info.value) == "No users found for the given person name."
