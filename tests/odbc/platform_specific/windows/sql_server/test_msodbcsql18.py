import pytest

from tests.odbc.platform_specific.sql_server import SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "ODBC Driver 18 for SQL Server"


@pytest.fixture(scope="module")
def suffix() -> str:
    return "TrustServerCertificate=yes;"


class TestSQLTablesW(SQLTablesWTest):
    pass
