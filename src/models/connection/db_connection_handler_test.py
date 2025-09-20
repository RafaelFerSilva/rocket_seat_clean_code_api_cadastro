import pytest
from .db_connection_handler import DbConnectionHandler

@pytest.mark.skip(reason="integration with DB")
def test_db_connection_handler():
    db_handler = DbConnectionHandler()
    assert db_handler.session is None

    with db_handler:
        assert db_handler.session is not None
