from typing import final

import pytest

from tests.odbc.platform_specific.mysql import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "MySQL ODBC 26.10 ANSI Driver"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    @property
    def expected_sql_collation_seq(self) -> str:
        return "latin1_swedish_ci"


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
