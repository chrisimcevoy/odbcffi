import pytest

from odbcffi.odbc.enums import SQLAttrODBCVersion
from odbcffi.odbc.environment import Environment


class TestEnvironmentHandle:
    def test_default_odbc_version(self, environment: Environment) -> None:

        assert environment.odbc_version == SQLAttrODBCVersion.SQL_OV_ODBC3

    @pytest.mark.parametrize("odbc_version", list(SQLAttrODBCVersion))
    def test_odbc_version_setter_getter(
        self,
        isolated_environment: Environment,
        odbc_version: SQLAttrODBCVersion,
    ) -> None:
        isolated_environment.odbc_version = odbc_version

        assert isolated_environment.odbc_version == odbc_version
