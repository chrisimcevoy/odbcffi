import pytest

from odbcffi.odbc.connection import Connection
from odbcffi.odbc.enums import SQLAttrAccessMode, SQLAttrAutocommit


class TestConnection:
    @pytest.mark.parametrize(
        "access_mode",
        list(SQLAttrAccessMode),
    )
    def test_access_mode(
        self,
        connection_rw: Connection,
        access_mode: SQLAttrAccessMode,
    ) -> None:
        connection_rw.access_mode = access_mode
        assert connection_rw.access_mode == access_mode

    @pytest.mark.parametrize(
        "autocommit",
        list(SQLAttrAutocommit),
    )
    def test_autocommit(
        self,
        connection_rw: Connection,
        autocommit: SQLAttrAutocommit,
    ) -> None:
        connection_rw.autocommit = autocommit
        assert connection_rw.autocommit == autocommit

    def test_max_concurrent_activities(self, connection_ro_open: Connection) -> None:
        actual: int = connection_ro_open.max_concurrent_activities

        assert actual in (0, 1)
