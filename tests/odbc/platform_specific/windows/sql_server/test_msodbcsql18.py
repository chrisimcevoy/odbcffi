from typing import final

import pytest

from tests.odbc.platform_specific.sql_server import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "ODBC Driver 18 for SQL Server"


@pytest.fixture(scope="module")
def suffix() -> str:
    return "TrustServerCertificate=yes;"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    pass


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
