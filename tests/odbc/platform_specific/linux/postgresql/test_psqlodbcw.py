from typing import final

import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.types import HDBC
from tests.odbc.platform_specific.postgresql import SQLGetInfoWTestForUnicodeDriver, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "PostgreSQL Unicode"


@final
class TestSQLGetInfoW(SQLGetInfoWTestForUnicodeDriver):
    def test_sql_async_dbc_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_async_dbc_functions(driver_manager, hdbc_ro)

    def test_sql_driver_aware_pooling_supported(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_driver_aware_pooling_supported(driver_manager, hdbc_ro)


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
