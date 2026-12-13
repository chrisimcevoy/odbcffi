import pytest

from odbcffi.odbc.enums import SQLAttrODBCVersion
from odbcffi.odbc.environment import Environment


class TestEnvironment:
    def test_default_odbc_version(self, environment_ro: Environment) -> None:

        assert environment_ro.odbc_version == SQLAttrODBCVersion.SQL_OV_ODBC3_80

    @pytest.mark.parametrize("odbc_version", list(SQLAttrODBCVersion))
    def test_odbc_version_setter_getter(
        self,
        environment_rw: Environment,
        odbc_version: SQLAttrODBCVersion,
    ) -> None:
        environment_rw.odbc_version = odbc_version

        assert environment_rw.odbc_version == odbc_version
