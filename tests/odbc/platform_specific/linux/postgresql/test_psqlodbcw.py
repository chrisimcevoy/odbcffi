import pytest

from tests.odbc.platform_specific.postgresql import SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "PostgreSQL Unicode"


class TestSQLTablesW(SQLTablesWTest):
    pass
