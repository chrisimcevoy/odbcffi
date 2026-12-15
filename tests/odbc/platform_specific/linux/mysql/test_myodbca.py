import pytest

from tests.odbc.platform_specific.mysql import SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "MySQL ODBC 26.10 ANSI Driver"


class TestSQLTablesW(SQLTablesWTest):
    pass
