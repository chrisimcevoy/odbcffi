import pytest

from tests.odbc.platform_specific.sql_server import SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "ODBC Driver 17 for SQL Server"


class TestSQLTablesW(SQLTablesWTest):
    pass
