from abc import ABC, abstractmethod
from typing import final

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import HandleType, SQLReturn
from odbcffi.odbc.helpers.diagnostics import get_diagnostics
from odbcffi.odbc.helpers.results import get_result_set
from odbcffi.odbc.types import HSTMT


class BaseSQLTablesWTest(ABC):
    @property
    @abstractmethod
    def expected_result_set_for_default_arguments(self) -> list[dict[str, str | None]]:
        raise NotImplementedError

    @property
    @abstractmethod
    def expected_result_set_for_all_catalog_names(self) -> list[dict[str, str | None]]:
        raise NotImplementedError

    @property
    @abstractmethod
    def expected_result_set_for_all_schema_names(self) -> list[dict[str, str | None]]:
        raise NotImplementedError

    @property
    @abstractmethod
    def expected_result_set_for_all_table_types(self) -> list[dict[str, str | None]]:
        raise NotImplementedError

    @final
    def test_default_arguments(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        sql_return = driver_manager.sql_tables_w(statement_handle=hstmt_ro)

        assert sql_return == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        assert actual == self.expected_result_set_for_default_arguments

    def test_all_catalog_names(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        sql_return = driver_manager.sql_tables_w(
            statement_handle=hstmt_ro,
            catalog_name="%",
            schema_name="",
            table_name="",
            table_type="",
        )

        assert sql_return == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        assert actual == self.expected_result_set_for_all_catalog_names

    def test_all_schema_names(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        sql_return = driver_manager.sql_tables_w(
            statement_handle=hstmt_ro,
            catalog_name="",
            schema_name="%",
            table_name="",
            table_type="",
        )

        assert sql_return == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        assert actual == self.expected_result_set_for_all_schema_names

    def test_all_table_types(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        sql_return = driver_manager.sql_tables_w(
            statement_handle=hstmt_ro,
            catalog_name="",
            schema_name="",
            table_name="",
            table_type="%",
        )

        assert sql_return == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS, get_diagnostics(
            driver_manager, hstmt_ro, HandleType.SQL_HANDLE_STMT
        )

        assert actual == self.expected_result_set_for_all_table_types
