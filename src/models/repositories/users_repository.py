from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.entities.users import Users
from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface

class UsersRepository(UsersRepositoryInterface):
    def __init__(self, db_conn_handler: DbConnectionHandler):
        self.__db_conn_handler = db_conn_handler

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        with self.__db_conn_handler as database:
            try:
                new_user = Users(person_name=person_name, age=age, height=height)
                database.session.add(new_user)
                database.session.commit()
            except Exception as e:
                database.session.rollback()
                raise e
    
    def select_user(self, person_name: str) -> list[Users]:
        with self.__db_conn_handler as database:
            users = (database.session.query(Users).filter_by(person_name=person_name).all())
            if not users:
                raise ValueError(f"Users with name {person_name} not found.")
            return users
