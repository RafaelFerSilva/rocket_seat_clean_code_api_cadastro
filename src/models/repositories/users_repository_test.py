import pytest
from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.entities.users import Users
from .users_repository import UsersRepository

@pytest.mark.skip(reason="Insert User in DB")
def test_users_repository():
    db_conn_handler = DbConnectionHandler()
    users_repo = UsersRepository(db_conn_handler)
    assert users_repo is not None
    assert isinstance(users_repo, UsersRepository)

    person_name = "test_user"
    age = 30
    height = 7.34

    users_repo.insert_user(person_name=person_name, age=age, height=height)

    users = users_repo.select_user(person_name=person_name)
    assert len(users) > 0
    assert users[0].person_name == person_name
    assert users[0].age == age
    assert users[0].height == height
    assert isinstance(users[0], Users)
