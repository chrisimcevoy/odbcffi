import pytest

from odbcffi.odbc.connection import Connection
from odbcffi.odbc.enums import SQLAttrAccessMode, SQLAttrAutocommit


class TestConnectionHandle:
    @pytest.mark.parametrize(
        "access_mode",
        list(SQLAttrAccessMode),
    )
    def test_access_mode(
        self,
        connection: Connection,
        access_mode: SQLAttrAccessMode,
    ) -> None:
        connection.access_mode = access_mode
        assert connection.access_mode == access_mode

    @pytest.mark.parametrize(
        "autocommit",
        list(SQLAttrAutocommit),
    )
    def test_autocommit(
        self,
        connection: Connection,
        autocommit: SQLAttrAutocommit,
    ) -> None:
        connection.autocommit = autocommit
        assert connection.autocommit == autocommit

    def test_max_concurrent_activities(self, open_connection: Connection) -> None:
        actual: int = open_connection.max_concurrent_activities

        assert actual in (0, 1)
