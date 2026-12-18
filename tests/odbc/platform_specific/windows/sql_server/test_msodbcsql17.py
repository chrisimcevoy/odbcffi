from typing import final

import pytest

from tests.odbc.platform_specific.sql_server import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "ODBC Driver 17 for SQL Server"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    pass


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
