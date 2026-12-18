from typing import final

import pytest

from tests.odbc.platform_specific.mysql import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "MySQL ODBC 26.10 Unicode Driver"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    @property
    def expected_sql_collation_seq(self) -> str:
        return "utf8mb4_0900_ai_ci"


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
