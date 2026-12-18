from typing import final

import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.types import HDBC
from tests.odbc.platform_specific.mysql import SQLGetInfoWTest, SQLTablesWTest


@pytest.fixture(scope="module")
def driver() -> str:
    return "MySQL ODBC 26.10 Unicode Driver"


@final
class TestSQLGetInfoW(SQLGetInfoWTest):
    @property
    def expected_sql_collation_seq(self) -> str:
        return "utf8mb4_0900_ai_ci"

    def test_sql_driver_aware_pooling_supported(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match="Unsupported option: 10024 to SQLGetInfo"):
            super().test_sql_driver_aware_pooling_supported(driver_manager, hdbc_ro)


@final
class TestSQLTablesW(SQLTablesWTest):
    pass
