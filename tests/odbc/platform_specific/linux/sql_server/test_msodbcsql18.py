from typing import final

import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.types import HDBC
from tests.odbc.platform_specific.sql_server import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "ODBC Driver 18 for SQL Server"


@pytest.fixture(scope="module")
def suffix() -> str:
    return "TrustServerCertificate=yes;"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    def test_sql_driver_aware_pooling_supported(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:
        with pytest.raises(AssertionError, match=r"Invalid information type"):
            super().test_sql_driver_aware_pooling_supported(driver_manager, hdbc_ro)


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
