import platform
from typing import TYPE_CHECKING, Literal

import pytest

from odbcffi.odbc.driver_manager import SQL_API_ODBC3_ALL_FUNCTIONS_SIZE, DriverManager
from odbcffi.odbc.enums import *
from odbcffi.odbc.ffi import *
from odbcffi.odbc.helpers.diagnostics import raise_odbc_error_from_diagnostics
from odbcffi.odbc.helpers.results import get_result_set
from odbcffi.odbc.macros import sql_func_exists
from odbcffi.odbc.types import HDBC, HENV, HSTMT
from tests.conftest import ConnectionInfo

if TYPE_CHECKING:
    from collections.abc import Sequence


class TestSQLCloseCursor:
    def test_reusing_statement_handle(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        # This test exercises calling SQLCloseCursor in-between SQLExecDirectW calls.
        # There are interesting differences of behaviour between drivers.
        # PostgreSQL drivers and Microsoft drivers seem to enforce that an active cursor
        # must be closed between executions.
        # FreeTDS seems to allow you to do that too, but only if the result set has been
        # fetched until SQL_NO_DATA is returned, otherwise it returns SQL_ERROR too.
        # MySQL drivers are the most lenient, allowing multiple executions for the same
        # statement handle irrespective of whether results are fetched or the active
        # cursor is closed.
        # In any case, this test simply checks that closing cursors between multiple
        # executions, which is what the programmer is supposed to so, works as expected.

        assert (
            driver_manager.sql_exec_direct_w(
                statement_handle=hstmt_ro,
                statement_text="SELECT 1 as foo;",
            )
            == SQLReturn.SQL_SUCCESS
        )

        assert get_result_set(driver_manager, hstmt_ro) == [{"foo": 1}]

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS

        assert (
            driver_manager.sql_exec_direct_w(
                statement_handle=hstmt_ro,
                statement_text="select 2 as bar;",
            )
            == SQLReturn.SQL_SUCCESS
        )

        assert get_result_set(driver_manager, hstmt_ro) == [{"bar": 2}]

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS


class TestSQLDriversW:
    def test_sql_drivers_w(self, driver_manager: DriverManager, henv_ro: HENV) -> None:

        driver_description = SQLWCharBuffer(num_chars=2)
        description_length_ptr = SQLSmallIntPointer()
        driver_attributes = SQLWCharBuffer(num_chars=2)
        attributes_length_ptr = SQLSmallIntPointer()
        direction = FetchDirection.SQL_FETCH_FIRST

        drivers: dict[str, dict[str, str]] = {}

        while True:
            sql_return = driver_manager.sql_drivers_w(
                environment_handle=henv_ro,
                direction=direction,
                driver_description=driver_description,
                description_length_ptr=description_length_ptr,
                driver_attributes=driver_attributes,
                attributes_length_ptr=attributes_length_ptr,
            )

            match sql_return:
                case SQLReturn.SQL_NO_DATA:
                    break
                case SQLReturn.SQL_SUCCESS:
                    direction = FetchDirection.SQL_FETCH_NEXT
                    # Fall through to the below
                case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                    raise_odbc_error_from_diagnostics(driver_manager, sql_return, henv_ro, HandleType.SQL_HANDLE_ENV)
                case SQLReturn.SQL_SUCCESS_WITH_INFO:
                    # Resize the buffers and iterate over drivers from the beginning.
                    if (x := description_length_ptr.dereference() + 1) > len(driver_description.cdata):
                        driver_description = SQLWCharBuffer(num_chars=x)
                    if (y := attributes_length_ptr.dereference() + 1) > len(driver_attributes.cdata):
                        driver_attributes = SQLWCharBuffer(num_chars=y)
                    direction = FetchDirection.SQL_FETCH_FIRST
                    drivers = {}
                    continue

            description = driver_description.decode(num_chars=description_length_ptr.dereference())
            attributes = driver_attributes.decode(num_chars=attributes_length_ptr.dereference())

            driver = {}

            for attribute in attributes.split("\x00"):
                if not attribute:
                    continue
                key, value = attribute.split("=", maxsplit=1)
                driver[key] = value

            drivers[description] = driver

        assert sql_return == SQLReturn.SQL_NO_DATA
        assert drivers
        for desc, attrs in drivers.items():
            assert desc
            for key, value in attrs.items():
                assert key, value


class TestSQLEndTran:
    @pytest.mark.parametrize(
        ("insert_statement_completion_type", "expected"),
        [(TransactionCompletionType.SQL_COMMIT, [{"id": 1}]), (TransactionCompletionType.SQL_ROLLBACK, [])],
    )
    def test_sql_end_tran_for_connection(
        self,
        driver_manager: DriverManager,
        hdbc_rw: HDBC,
        insert_statement_completion_type: TransactionCompletionType,
        expected: list[dict[str, int]],
    ) -> None:
        """Assert that calling SQLEndTran on a connection handle commits or rolls back as requested."""

        # Test won't work if the driver does not support transactions
        txn_capable_ptr = SQLUSmallIntEnumPointer(SQLTxnCapable)
        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_rw,
                info_type=InfoType.SQL_TXN_CAPABLE,
                info_value_ptr=txn_capable_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )
        if txn_capable_ptr.dereference() == SQLTxnCapable.SQL_TC_NONE:
            pytest.skip("Driver does not support transactions.")

        # Make sure the connection is in "manual commit" mode.
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
                value=SQLAttrAutocommit.SQL_AUTOCOMMIT_OFF,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # How does a commit affect cursors?
        cursor_commit_behavior_ptr = SQLUSmallIntEnumPointer(SQLCursorCommitBehavior)
        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_rw,
                info_type=InfoType.SQL_CURSOR_COMMIT_BEHAVIOR,
                info_value_ptr=cursor_commit_behavior_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )
        cursor_commit_behavior = cursor_commit_behavior_ptr.dereference()

        # Allocate a statement handle
        hstmt_ptr = HSTMTPointer()
        assert (
            driver_manager.sql_alloc_handle(
                handle_type=HandleType.SQL_HANDLE_STMT, input_handle=hdbc_rw, output_handle_ptr=hstmt_ptr
            )
            == SQLReturn.SQL_SUCCESS
        )
        hstmt = hstmt_ptr.dereference()

        # Drop & create a table with one int column.
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "drop table if exists test_sql_end_tran_for_connection;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA, SQLReturn.SQL_SUCCESS_WITH_INFO)
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "create table test_sql_end_tran_for_connection (id integer);",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_DBC,
                handle=hdbc_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # Insert one row to that table.
        # Either roll back or commit the transaction.
        assert (
            driver_manager.sql_exec_direct_w(
                hstmt,
                "insert into test_sql_end_tran_for_connection (id) values (1);",
            )
            == SQLReturn.SQL_SUCCESS
        )
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_DBC,
                handle=hdbc_rw,
                completion_type=insert_statement_completion_type,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # Fetch the result set.
        assert (
            driver_manager.sql_exec_direct_w(
                hstmt,
                "select id from test_sql_end_tran_for_connection;",
            )
            == SQLReturn.SQL_SUCCESS
        )
        actual = get_result_set(driver_manager, hstmt)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_DBC,
                handle=hdbc_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )
        if cursor_commit_behavior == SQLCursorCommitBehavior.SQL_CB_PRESERVE:
            driver_manager.sql_close_cursor(hstmt)

        assert actual == expected

        # Drop the table
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "drop table if exists test_sql_end_tran_for_connection;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA, SQLReturn.SQL_SUCCESS_WITH_INFO)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_DBC,
                handle=hdbc_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )

    @pytest.mark.parametrize(
        ("insert_statement_completion_type", "expected"),
        [(TransactionCompletionType.SQL_COMMIT, [{"id": 1}]), (TransactionCompletionType.SQL_ROLLBACK, [])],
    )
    def test_sql_end_tran_for_environment(
        self,
        driver_manager: DriverManager,
        henv_rw: HENV,
        hdbc_rw: HDBC,
        insert_statement_completion_type: TransactionCompletionType,
        expected: list[dict[str, int]],
    ) -> None:
        """Assert that calling SQLEndTran on an environment handle commits or rolls back as requested."""

        # Test won't work if the driver does not support transactions
        SQLUSmallIntEnumPointer(SQLTxnCapable)

        # Make sure the connection is in "manual commit" mode.
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
                value=SQLAttrAutocommit.SQL_AUTOCOMMIT_OFF,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # How does a commit affect cursors?
        cursor_commit_behavior_ptr = SQLUSmallIntEnumPointer(SQLCursorCommitBehavior)
        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_rw,
                info_type=InfoType.SQL_CURSOR_COMMIT_BEHAVIOR,
                info_value_ptr=cursor_commit_behavior_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )
        cursor_commit_behavior = cursor_commit_behavior_ptr.dereference()

        # Allocate a statement handle
        hstmt_ptr = HSTMTPointer()
        assert (
            driver_manager.sql_alloc_handle(
                handle_type=HandleType.SQL_HANDLE_STMT, input_handle=hdbc_rw, output_handle_ptr=hstmt_ptr
            )
            == SQLReturn.SQL_SUCCESS
        )
        hstmt = hstmt_ptr.dereference()

        # Drop & create a table with one int column.
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "drop table if exists test_sql_end_tran_for_environment;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA, SQLReturn.SQL_SUCCESS_WITH_INFO)
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "create table test_sql_end_tran_for_environment (id integer);",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_ENV,
                handle=henv_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # Insert one row to that table.
        # Either roll back or commit the transaction.
        assert (
            driver_manager.sql_exec_direct_w(
                hstmt,
                "insert into test_sql_end_tran_for_environment (id) values (1);",
            )
            == SQLReturn.SQL_SUCCESS
        )
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_ENV,
                handle=henv_rw,
                completion_type=insert_statement_completion_type,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # Fetch the result set.
        assert (
            driver_manager.sql_exec_direct_w(
                hstmt,
                "select id from test_sql_end_tran_for_environment;",
            )
            == SQLReturn.SQL_SUCCESS
        )
        actual = get_result_set(driver_manager, hstmt)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_ENV,
                handle=henv_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )
        if cursor_commit_behavior == SQLCursorCommitBehavior.SQL_CB_PRESERVE:
            driver_manager.sql_close_cursor(hstmt)

        assert actual == expected

        # Drop the table.
        assert driver_manager.sql_exec_direct_w(
            hstmt,
            "drop table if exists test_sql_end_tran_for_environment;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_NO_DATA, SQLReturn.SQL_SUCCESS_WITH_INFO)
        assert (
            driver_manager.sql_end_tran(
                handle_type=HandleType.SQL_HANDLE_ENV,
                handle=henv_rw,
                completion_type=TransactionCompletionType.SQL_COMMIT,
            )
            == SQLReturn.SQL_SUCCESS
        )


class TestSQLExecDirectW:
    def test_select_1(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:

        expected = [{"foo": 1}]

        assert (
            driver_manager.sql_exec_direct_w(
                statement_handle=hstmt_ro,
                statement_text="select 1 as foo;",
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS

        assert actual == expected

    def test_escape_ucase(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:
        if (
            sql_return := driver_manager.sql_exec_direct_w(
                statement_handle=hstmt_ro,
                statement_text="SELECT {fn UCASE('hi')} as upper_hi",
            )
        ) in (SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE):
            raise_odbc_error_from_diagnostics(driver_manager, sql_return, hstmt_ro, HandleType.SQL_HANDLE_STMT)

        actual = get_result_set(driver_manager, hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS

        assert actual == [{"upper_hi": "HI"}]


class TestSQLGetFunctions:
    def test_sql_api_all_functions(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        ptr = SQLUSmallIntArray(length=100)

        sql_return = driver_manager.sql_get_functions(
            connection_handle=hdbc_ro, function_id=SQLApi.SQL_API_ALL_FUNCTIONS, supported_ptr=ptr
        )

        assert sql_return == SQLReturn.SQL_SUCCESS

        actual: Sequence[int] = ptr.dereference()

        assert len(actual) == 100
        assert all(isinstance(element, int) for element in actual)
        assert actual[SQLApi.SQL_API_SQLALLOCENV] == 1

    def test_sql_api_odbc3_all_functions(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        ptr = SQLUSmallIntArray(length=SQL_API_ODBC3_ALL_FUNCTIONS_SIZE)

        sql_return = driver_manager.sql_get_functions(hdbc_ro, SQLApi.SQL_API_ODBC3_ALL_FUNCTIONS, ptr)

        assert sql_return == SQLReturn.SQL_SUCCESS

        actual: Sequence[int] = ptr.dereference()

        assert len(actual) == SQL_API_ODBC3_ALL_FUNCTIONS_SIZE
        assert all(isinstance(element, int) for element in actual)
        assert sql_func_exists(actual, SQLApi.SQL_API_SQLALLOCHANDLE)

    def test_sql_api_sqlallochandle(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_functions(
                connection_handle=hdbc_ro,
                function_id=SQLApi.SQL_API_SQLALLOCHANDLE,
                supported_ptr=ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = ptr.dereference()

        assert actual == 1


class TestSQLGetInfoW:
    def test_sql_accessible_procedures(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ACCESSIBLE_PROCEDURES,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in {"Y", "N"}

    def test_sql_accessible_tables(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ACCESSIBLE_TABLES,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in {"Y", "N"}

    def test_sql_active_environments(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ACTIVE_ENVIRONMENTS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert isinstance(actual, int)
        assert actual >= 0

    def test_sql_aggregate_functions(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLAggregateFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_AGGREGATE_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAggregateFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLAggregateFunctions)

    def test_sql_alter_domain(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLAlterDomain)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ALTER_DOMAIN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAlterDomain = info_value_ptr.dereference()

        assert isinstance(actual, SQLAlterDomain)

    def test_sql_alter_table(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLAlterTable)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ALTER_TABLE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAlterTable = info_value_ptr.dereference()

        assert isinstance(actual, SQLAlterTable)

    def test_sql_async_dbc_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLAsyncDbcFunctions)

        if (
            connection_info.driver == "FreeTDS"
            or connection_info.driver.startswith("PostgreSQL")
            or connection_info.driver == "SQL Server"
        ):
            sql_return = SQLReturn.SQL_ERROR
        else:
            sql_return = SQLReturn.SQL_SUCCESS

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ASYNC_DBC_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLAsyncDbcFunctions = info_value_ptr.dereference()
            assert isinstance(actual, SQLAsyncDbcFunctions)

    def test_sql_async_mode(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLAsyncMode)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ASYNC_MODE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAsyncMode = info_value_ptr.dereference()

        assert isinstance(actual, SQLAsyncMode)

    def test_sql_batch_row_count(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLBatchRowCount)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_BATCH_ROW_COUNT,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLBatchRowCount = info_value_ptr.dereference()

        assert isinstance(actual, SQLBatchRowCount)

    def test_sql_batch_support(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLBatchSupport)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_BATCH_SUPPORT,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLBatchSupport = info_value_ptr.dereference()

        assert isinstance(actual, SQLBatchSupport)

    def test_sql_bookmark_persistence(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLBookmarkPersistence)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_BOOKMARK_PERSISTENCE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLBookmarkPersistence = info_value_ptr.dereference()

        assert isinstance(actual, SQLBookmarkPersistence)

    def test_sql_catalog_location(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLCatalogLocation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CATALOG_LOCATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCatalogLocation = info_value_ptr.dereference()

        assert isinstance(actual, SQLCatalogLocation)

    def test_sql_catalog_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CATALOG_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_catalog_name_separator(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=2)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CATALOG_NAME_SEPARATOR,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_catalog_term(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=20)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CATALOG_TERM,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_catalog_usage(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCatalogUsage)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CATALOG_USAGE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCatalogUsage = info_value_ptr.dereference()

        assert isinstance(actual, SQLCatalogUsage)

    def test_sql_collation_seq(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        # Not implemented in FreeTDS
        # https://github.com/FreeTDS/freetds/blob/217ffa7674ae3462c5d663ae2df579a98f44c348/src/odbc/odbc.c#L5551-L5554
        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "FreeTDS" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLWCharBuffer(num_chars=50)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_COLLATION_SEQ,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

            assert isinstance(actual, str)

    def test_sql_column_alias(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_COLUMN_ALIAS,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_concat_null_behavior(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLConcatNullBehavior)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONCAT_NULL_BEHAVIOR,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConcatNullBehavior = info_value_ptr.dereference()

        assert actual in list(SQLConcatNullBehavior)

    def test_sql_convert_bigint(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        # At time of writing, this is not supported in FreeTDS.
        # https://github.com/FreeTDS/freetds/blob/217ffa7674ae3462c5d663ae2df579a98f44c348/src/odbc/odbc.c#L5564
        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "FreeTDS" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_BIGINT,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_binary(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_BINARY,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_bit(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_BIT,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_char(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_CHAR,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_date(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        # At time of writing, this is not supported in FreeTDS.
        # https://github.com/FreeTDS/freetds/blob/217ffa7674ae3462c5d663ae2df579a98f44c348/src/odbc/odbc.c#L5564
        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "FreeTDS" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_DATE,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_decimal(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_DECIMAL,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_double(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        # At time of writing, FreeTDS does not implement SQL_CONVERT_DOUBLE

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "FreeTDS" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_DOUBLE,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_float(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_FLOAT,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvertFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLConvertFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvertFunctions)

    def test_sql_convert_guid(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        # At time of writing, this is not supported in FreeTDS.
        # https://github.com/FreeTDS/freetds/blob/217ffa7674ae3462c5d663ae2df579a98f44c348/src/odbc/odbc.c#L5564
        #
        # psqlodbc and mysqlodbc do not implement it either.
        #
        # Microsoft's ODBC driver and MDAC are the only ones that support it.
        sql_return = SQLReturn.SQL_SUCCESS if "SQL Server" in connection_info.driver else SQLReturn.SQL_ERROR

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_GUID,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_integer(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_INTEGER,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_interval_day_time(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = (
            SQLReturn.SQL_ERROR
            if connection_info.driver
            in (
                "FreeTDS",
                "PostgreSQL Unicode",
                "PostgreSQL ANSI",
            )
            else SQLReturn.SQL_SUCCESS
        )

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_INTERVAL_DAY_TIME,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_interval_year_month(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = (
            SQLReturn.SQL_ERROR
            if connection_info.driver
            in (
                "FreeTDS",
                "PostgreSQL Unicode",
                "PostgreSQL ANSI",
            )
            else SQLReturn.SQL_SUCCESS
        )

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_INTERVAL_YEAR_MONTH,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_longvarbinary(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_LONGVARBINARY,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_longvarchar(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_LONGVARCHAR,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_numeric(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_NUMERIC,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_real(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_REAL,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_smallint(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_SMALLINT,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_time(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "FreeTDS" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_TIME,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_timestamp(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_TIMESTAMP,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_tinyint(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_TINYINT,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_varbinary(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_VARBINARY,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_varchar(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        driver_manager.sql_get_info_w(
            connection_handle=hdbc_ro,
            info_type=InfoType.SQL_CONVERT_VARCHAR,
            info_value_ptr=info_value_ptr,
        )

        actual: SQLConvert = info_value_ptr.dereference()

        assert isinstance(actual, SQLConvert)

    def test_sql_convert_wchar(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "PostgreSQL ANSI" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_WCHAR,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_wlongvarchar(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "PostgreSQL ANSI" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_WLONGVARCHAR,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_convert_wvarchar(
        self, driver_manager: DriverManager, hdbc_ro: HDBC, connection_info: ConnectionInfo
    ) -> None:

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver == "PostgreSQL ANSI" else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLConvert)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CONVERT_WVARCHAR,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLConvert = info_value_ptr.dereference()
            assert isinstance(actual, SQLConvert)

    def test_sql_correlation_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLCorrelationName)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CORRELATION_NAME,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCorrelationName = info_value_ptr.dereference()

        assert isinstance(actual, SQLCorrelationName)
        assert actual in list(SQLCorrelationName)

    def test_sql_create_assertion(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateAssertion)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_ASSERTION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateAssertion = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateAssertion)

    def test_sql_create_character_set(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateCharacterSet)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_CHARACTER_SET,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateCharacterSet = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateCharacterSet)

    def test_sql_create_collation(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateCollation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_COLLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateCollation = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateCollation)

    def test_sql_create_domain(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateDomain)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_DOMAIN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateDomain = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateDomain)

    def test_sql_create_schema(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateSchema)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_SCHEMA,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateSchema = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateSchema)

    def test_sql_create_table(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateTable)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_TABLE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateTable = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateTable)

    def test_sql_create_translation(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateTranslation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_TRANSLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateTranslation = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateTranslation)

    def test_sql_create_view(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCreateView)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CREATE_VIEW,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCreateView = info_value_ptr.dereference()

        assert isinstance(actual, SQLCreateView)

    def test_sql_cursor_commit_behavior(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLCursorCommitBehavior)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CURSOR_COMMIT_BEHAVIOR,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorCommitBehavior = info_value_ptr.dereference()

        assert actual in list(SQLCursorCommitBehavior)

    def test_sql_cursor_rollback_behavior(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLCursorRollbackBehavior)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CURSOR_ROLLBACK_BEHAVIOR,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorRollbackBehavior = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorRollbackBehavior)

    def test_sql_cursor_sensitivity(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver.startswith("PostgreSQL") else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerEnumPointer(SQLCursorSensitivity)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_CURSOR_SENSITIVITY,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLCursorSensitivity = info_value_ptr.dereference()
            assert actual in list(SQLCursorSensitivity)

    def test_sql_data_source_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DATA_SOURCE_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == ""

    def test_sql_data_source_read_only(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DATA_SOURCE_READ_ONLY,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_database_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        expected: str = {
            "Microsoft SQL Server": "master",
            "MySQL": "mysql",
            "PostgreSQL": "",
        }[connection_info.dbms_name]

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DATABASE_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == expected

    def test_sql_datetime_literals(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        # Not implemented in psqlodbc
        # https://github.com/postgresql-interfaces/psqlodbc/blob/863a0e938dd50c7b68208484bdc3ef8b00735a92/info.c#L1057
        sql_return = SQLReturn.SQL_ERROR if connection_info.driver.startswith("PostgreSQL") else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDatetimeLiterals)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DATETIME_LITERALS,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLDatetimeLiterals = info_value_ptr.dereference()
            assert isinstance(actual, SQLDatetimeLiterals)

    def test_sql_dbms_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DBMS_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == connection_info.dbms_name

    def test_sql_dbms_ver(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DBMS_VER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_ddl_index(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDdlIndex)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DDL_INDEX,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual = info_value_ptr.dereference()

        assert isinstance(actual, SQLDdlIndex)

    def test_sql_default_txn_isolation(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        expected = (
            SQLTxnIsolationOption.SQL_TXN_READ_COMMITTED
            if connection_info.dbms_name != "MySQL"
            # Per ODBC spec: 0 means transaction isolation is unsupported
            else SQLTxnIsolationOption(0)
        )

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLTxnIsolationOption)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DEFAULT_TXN_ISOLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTxnIsolationOption = info_value_ptr.dereference()

        assert actual == expected

    def test_sql_driver_aware_pooling_supported(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        # Only implemented by Windows driver managers, seemingly...
        sql_return = SQLReturn.SQL_SUCCESS if platform.system() == "Windows" else SQLReturn.SQL_ERROR

        info_value_ptr = SQLUIntegerEnumPointer(SQLDriverAwarePoolingSupported)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DRIVER_AWARE_POOLING_SUPPORTED,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLDriverAwarePoolingSupported = info_value_ptr.dereference()
            assert isinstance(actual, SQLDriverAwarePoolingSupported)

    def test_sql_describe_parameter(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DESCRIBE_PARAMETER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_dm_ver(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DM_VER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_driver_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DRIVER_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_driver_odbc_ver(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DRIVER_ODBC_VER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_driver_ver(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DRIVER_VER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_drop_assertion(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropAssertion)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_ASSERTION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropAssertion = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropAssertion)

    def test_sql_drop_character_set(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropCharacterSet)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_CHARACTER_SET,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropCharacterSet = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropCharacterSet)

    def test_sql_drop_collation(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropCollation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_COLLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropCollation = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropCollation)

    def test_sql_drop_domain(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropDomain)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_DOMAIN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropDomain = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropDomain)

    def test_sql_drop_schema(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropSchema)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_SCHEMA,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropSchema = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropSchema)

    def test_sql_drop_table(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropTable)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_TABLE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropTable = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropTable)

    def test_sql_drop_translation(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropTranslation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_TRANSLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropTranslation = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropTranslation)

    def test_sql_drop_view(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLDropView)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DROP_VIEW,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLDropView = info_value_ptr.dereference()

        assert isinstance(actual, SQLDropView)

    def test_sql_dynamic_cursor_attributes_1(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes1)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DYNAMIC_CURSOR_ATTRIBUTES1,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes1 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes1)

    def test_sql_dynamic_cursor_attributes_2(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes2)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_DYNAMIC_CURSOR_ATTRIBUTES2,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes2 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes2)

    def test_sql_expressions_in_order_by(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_EXPRESSIONS_IN_ORDERBY,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_file_usage(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLFileUsage)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_FILE_USAGE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLFileUsage = info_value_ptr.dereference()

        assert isinstance(actual, SQLFileUsage)
        assert actual in list(SQLFileUsage)

    def test_sql_forward_only_cursor_attributes_1(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes1)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_FORWARD_ONLY_CURSOR_ATTRIBUTES1,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes1 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes1)

    def test_sql_forward_only_cursor_attributes_2(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes2)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_FORWARD_ONLY_CURSOR_ATTRIBUTES2,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes2 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes2)

    def test_sql_getdata_extensions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLGetDataExtensions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_GETDATA_EXTENSIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLGetDataExtensions = info_value_ptr.dereference()

        assert isinstance(actual, SQLGetDataExtensions)

    def test_sql_group_by(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLGroupBy)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_GROUP_BY,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLGroupBy = info_value_ptr.dereference()

        assert isinstance(actual, SQLGroupBy)

    def test_sql_identifier_case(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLIdentifierCase)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_IDENTIFIER_CASE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLIdentifierCase = info_value_ptr.dereference()

        assert actual in list(SQLIdentifierCase)

    def test_sql_identifier_quote_char(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        expected = "`" if connection_info.dbms_name == "MySQL" else '"'

        info_value_ptr = SQLWCharBuffer(num_chars=2)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_IDENTIFIER_QUOTE_CHAR,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == expected

    def test_sql_index_keywords(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLIndexKeywords)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_INDEX_KEYWORDS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLIndexKeywords = info_value_ptr.dereference()

        assert isinstance(actual, SQLIndexKeywords)

    def test_sql_info_schema_views(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLInfoSchemaViews)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_INFO_SCHEMA_VIEWS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLInfoSchemaViews = info_value_ptr.dereference()

        assert isinstance(actual, SQLInfoSchemaViews)

    def test_sql_insert_statement(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLInsertStatement)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_INSERT_STATEMENT,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLInsertStatement = info_value_ptr.dereference()

        assert isinstance(actual, SQLInsertStatement)

    def test_sql_integrity(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_INTEGRITY,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_keyset_cursor_attributes_1(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes1)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_KEYSET_CURSOR_ATTRIBUTES1,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes1 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes1)

    def test_sql_keyset_cursor_attributes_2(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes2)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_KEYSET_CURSOR_ATTRIBUTES2,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes2 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes2)

    def test_sql_keywords(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=2000)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_KEYWORDS,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        # no `assert actual` here because postgres returns an empty string.

    def test_sql_like_escape_clause(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_LIKE_ESCAPE_CLAUSE,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_max_async_concurrent_statements(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        # Not implemented in psqlodbc
        sql_return = SQLReturn.SQL_ERROR if connection_info.driver.startswith("PostgreSQL") else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_ASYNC_CONCURRENT_STATEMENTS,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: int = info_value_ptr.dereference()
            assert actual >= 0

    def test_sql_max_binary_literal_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_BINARY_LITERAL_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_catalog_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_CATALOG_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_char_literal_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_CHAR_LITERAL_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_column_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMN_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_columns_in_group_by(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMNS_IN_GROUP_BY,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_columns_in_index(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMNS_IN_INDEX,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_columns_in_order_by(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMNS_IN_ORDER_BY,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_columns_in_select(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMNS_IN_SELECT,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_columns_in_table(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_COLUMNS_IN_TABLE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_concurrent_activities(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_CONCURRENT_ACTIVITIES,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual in (0, 1)

    def test_sql_max_cursor_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_CURSOR_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_driver_connections(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_DRIVER_CONNECTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_identifier_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_IDENTIFIER_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_index_size(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_INDEX_SIZE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_procedure_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_PROCEDURE_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_row_size(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_ROW_SIZE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_row_size_includes_long(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_ROW_SIZE_INCLUDES_LONG,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_max_schema_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_SCHEMA_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_statement_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_STATEMENT_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_table_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_TABLE_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_tables_in_select(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_TABLES_IN_SELECT,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_max_user_name_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MAX_USER_NAME_LEN,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: int = info_value_ptr.dereference()

        assert actual >= 0

    def test_sql_mult_result_sets(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MULT_RESULT_SETS,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_multiple_active_txn(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_MULTIPLE_ACTIVE_TXN,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_need_long_data_len(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_NEED_LONG_DATA_LEN,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_non_nullable_columns(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLNonNullableColumns)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_NON_NULLABLE_COLUMNS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLNonNullableColumns = info_value_ptr.dereference()

        assert isinstance(actual, SQLNonNullableColumns)
        assert actual in list(SQLNonNullableColumns)

    def test_sql_null_collation(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLNullCollation)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_NULL_COLLATION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLNullCollation = info_value_ptr.dereference()

        assert isinstance(actual, SQLNullCollation)
        assert actual in list(SQLNullCollation)

    def test_sql_numeric_functions(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLNumericFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_NUMERIC_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLNumericFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLNumericFunctions)

    def test_sql_odbc_interface_conformance(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLOdbcInterfaceConformance)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ODBC_INTERFACE_CONFORMANCE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLOdbcInterfaceConformance = info_value_ptr.dereference()

        assert isinstance(actual, SQLOdbcInterfaceConformance)

    def test_sql_odbc_sag_cli_conformance(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        expected = (
            SQLOdbcSagCliConformance.SQL_OSCC_COMPLIANT
            if connection_info.dbms_name == "MySQL"
            else SQLOdbcSagCliConformance.SQL_OSCC_NOT_COMPLIANT
        )

        info_value_ptr = SQLUSmallIntEnumPointer(SQLOdbcSagCliConformance)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ODBC_SAG_CLI_CONFORMANCE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLOdbcSagCliConformance = info_value_ptr.dereference()

        assert actual == expected

    def test_sql_odbc_sql_conformance(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLSmallIntEnumPointer(SQLOdbcSqlConformance)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ODBC_SQL_CONFORMANCE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLOdbcSqlConformance = info_value_ptr.dereference()

        assert actual == SQLOdbcSqlConformance.SQL_OSC_CORE

    def test_sql_odbc_ver(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=15)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ODBC_VER,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_oj_capabilities(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLOuterJoinCapabilities)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_OJ_CAPABILITIES,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLOuterJoinCapabilities = info_value_ptr.dereference()

        assert isinstance(actual, SQLOuterJoinCapabilities)

    def test_sql_order_by_columns_in_select(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ORDER_BY_COLUMNS_IN_SELECT,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_outer_joins(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharStrEnumBuffer(SQLOuterJoins)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_OUTER_JOINS,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLOuterJoins = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, SQLOuterJoins)

    def test_sql_param_array_row_counts(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLParamArrayRowCounts)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_PARAM_ARRAY_ROW_COUNTS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLParamArrayRowCounts = info_value_ptr.dereference()

        assert isinstance(actual, SQLParamArrayRowCounts)

    def test_sql_param_array_selects(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLParamArraySelects)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_PARAM_ARRAY_SELECTS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLParamArraySelects = info_value_ptr.dereference()

        assert isinstance(actual, SQLParamArraySelects)

    def test_sql_procedure_term(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=50)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_PROCEDURE_TERM,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_procedures(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_PROCEDURES,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_quoted_identifier_case(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLIdentifierCase)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_QUOTED_IDENTIFIER_CASE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLIdentifierCase = info_value_ptr.dereference()

        assert isinstance(actual, SQLIdentifierCase)

    def test_sql_row_updates(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBooleanBuffer()
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_ROW_UPDATES,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: Literal["Y", "N"] = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual in ("Y", "N")

    def test_sql_schema_term(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        expected = {
            "Microsoft SQL Server": "owner",
            "MySQL": "",
            "PostgreSQL": "schema",
        }[connection_info.dbms_name]

        info_value_ptr = SQLWCharBuffer(num_chars=50)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SCHEMA_TERM,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == expected

    def test_sql_schema_usage(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSchemaUsage)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro, info_type=InfoType.SQL_SCHEMA_USAGE, info_value_ptr=info_value_ptr
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSchemaUsage = info_value_ptr.dereference()

        assert isinstance(actual, SQLSchemaUsage)

    def test_sql_scroll_concurrency(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLIntegerBitmaskPointer(SQLScrollConcurrency)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro, info_type=InfoType.SQL_SCROLL_CONCURRENCY, info_value_ptr=info_value_ptr
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLScrollConcurrency = info_value_ptr.dereference()

        assert isinstance(actual, SQLScrollConcurrency)

    def test_sql_scroll_options(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLScrollOptions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro, info_type=InfoType.SQL_SCROLL_OPTIONS, info_value_ptr=info_value_ptr
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLScrollOptions = info_value_ptr.dereference()

        assert isinstance(actual, SQLScrollOptions)

    def test_sql_search_pattern_escape(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=3)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SEARCH_PATTERN_ESCAPE,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert actual == "\\"

    def test_sql_server_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=50)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SERVER_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_special_characters(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SPECIAL_CHARACTERS,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_sql_conformance(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerEnumPointer(SQLSqlConformance)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL_CONFORMANCE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSqlConformance = info_value_ptr.dereference()

        assert isinstance(actual, SQLSqlConformance)

    def test_sql_sql92_datetime_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92DatetimeFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_DATETIME_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92DatetimeFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92DatetimeFunctions)

    def test_sql_sql92_foreign_key_delete_rule(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92ForeignKeyDeleteRule)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_FOREIGN_KEY_DELETE_RULE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92ForeignKeyDeleteRule = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92ForeignKeyDeleteRule)

    def test_sql_sql92_foreign_key_update_rule(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92ForeignKeyUpdateRule)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_FOREIGN_KEY_UPDATE_RULE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92ForeignKeyUpdateRule = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92ForeignKeyUpdateRule)

    def test_sql_sql92_grant(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92Grant)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_GRANT,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92Grant = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92Grant)

    def test_sql_sql92_numeric_value_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92NumericValueFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_NUMERIC_VALUE_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92NumericValueFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92NumericValueFunctions)

    def test_sql_sql92_predicates(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92Predicates)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_PREDICATES,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92Predicates = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92Predicates)

    def test_sql_sql92_relational_join_operators(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92RelationalJoinOperators)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_RELATIONAL_JOIN_OPERATORS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92RelationalJoinOperators = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92RelationalJoinOperators)

    def test_sql_sql92_revoke(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92Revoke)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_REVOKE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92Revoke = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92Revoke)

    def test_sql_sql92_row_value_constructor(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92RowValueConstructor)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_ROW_VALUE_CONSTRUCTOR,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92RowValueConstructor = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92RowValueConstructor)

    def test_sql_sql92_string_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92StringFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_STRING_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92StringFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92StringFunctions)

    def test_sql_sql92_value_expressions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSql92ValueExpressions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SQL92_VALUE_EXPRESSIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSql92ValueExpressions = info_value_ptr.dereference()

        assert isinstance(actual, SQLSql92ValueExpressions)

    def test_sql_standard_cli_conformance(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        # Not implemented in psqlodbc
        # https://github.com/postgresql-interfaces/psqlodbc/blob/863a0e938dd50c7b68208484bdc3ef8b00735a92/info.c#L1065

        sql_return = SQLReturn.SQL_ERROR if connection_info.driver.startswith("PostgreSQL") else SQLReturn.SQL_SUCCESS

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLStandardCliConformance)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_STANDARD_CLI_CONFORMANCE,
                info_value_ptr=info_value_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: SQLStandardCliConformance = info_value_ptr.dereference()
            assert isinstance(actual, SQLStandardCliConformance)

    def test_sql_static_cursor_attributes_1(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes1)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_STATIC_CURSOR_ATTRIBUTES1,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes1 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes1)

    def test_sql_static_cursor_attributes_2(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLCursorAttributes2)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_STATIC_CURSOR_ATTRIBUTES2,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLCursorAttributes2 = info_value_ptr.dereference()

        assert isinstance(actual, SQLCursorAttributes2)

    def test_sql_string_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLStringFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_STRING_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLStringFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLStringFunctions)

    def test_sql_subqueries(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSubqueries)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SUBQUERIES,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSubqueries = info_value_ptr.dereference()

        assert isinstance(actual, SQLSubqueries)

    def test_sql_system_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLSystemFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_SYSTEM_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLSystemFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLSystemFunctions)

    def test_sql_table_term(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=50)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TABLE_TERM,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)
        assert actual

    def test_sql_timedate_add_intervals(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLTimestampIntervals)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TIMEDATE_ADD_INTERVALS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTimestampIntervals = info_value_ptr.dereference()

        assert isinstance(actual, SQLTimestampIntervals)

    def test_sql_timedate_diff_intervals(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLTimestampIntervals)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TIMEDATE_DIFF_INTERVALS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTimestampIntervals = info_value_ptr.dereference()

        assert isinstance(actual, SQLTimestampIntervals)

    def test_sql_timedate_functions(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLTimeDateFunctions)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TIMEDATE_FUNCTIONS,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTimeDateFunctions = info_value_ptr.dereference()

        assert isinstance(actual, SQLTimeDateFunctions)

    def test_sql_txn_capable(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUSmallIntEnumPointer(SQLTxnCapable)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TXN_CAPABLE,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTxnCapable = info_value_ptr.dereference()

        assert isinstance(actual, SQLTxnCapable)
        assert actual in SQLTxnCapable

    def test_sql_txn_isolation_option(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLTxnIsolationOption)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_TXN_ISOLATION_OPTION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLTxnIsolationOption = info_value_ptr.dereference()

        assert isinstance(actual, SQLTxnIsolationOption)

    def test_sql_union(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        info_value_ptr = SQLUIntegerBitmaskPointer(SQLUnion)

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_UNION,
                info_value_ptr=info_value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLUnion = info_value_ptr.dereference()

        assert isinstance(actual, SQLUnion)

    def test_sql_user_name(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:

        info_value_ptr = SQLWCharBuffer(num_chars=100)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_USER_NAME,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())

        assert isinstance(actual, str)

    def test_xopen_cli_year(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
        connection_info: ConnectionInfo,
    ) -> None:

        # Not sure why, but it only fails with pgsql on Windows...
        sql_return = (
            SQLReturn.SQL_ERROR
            if platform.system() == "Windows" and connection_info.driver.startswith("PostgreSQL")
            else SQLReturn.SQL_SUCCESS
        )

        info_value_ptr = SQLWCharBuffer(num_chars=5)
        string_length_ptr = SQLSmallIntPointer()

        assert (
            driver_manager.sql_get_info_w(
                connection_handle=hdbc_ro,
                info_type=InfoType.SQL_XOPEN_CLI_YEAR,
                info_value_ptr=info_value_ptr,
                string_length_ptr=string_length_ptr,
            )
            == sql_return
        )

        if sql_return == SQLReturn.SQL_SUCCESS:
            actual: str = info_value_ptr.decode(num_bytes=string_length_ptr.dereference())
            assert isinstance(actual, str)
            assert actual


class TestSQLGetSetConnectAttr:
    @pytest.mark.parametrize("expected", list(SQLAttrAccessMode))
    def test_sql_attr_access_mode_before_connected(
        self,
        driver_manager: DriverManager,
        hdbc: HDBC,
        expected: SQLAttrAccessMode,
    ) -> None:
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc,
                attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrAccessMode)

        assert (
            driver_manager.sql_get_connect_attr_w(
                connection_handle=hdbc,
                attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrAccessMode = value_ptr.dereference()

        assert actual == expected

    @pytest.mark.parametrize("expected", list(SQLAttrAccessMode))
    def test_sql_attr_access_mode_after_connected(
        self, driver_manager: DriverManager, hdbc_rw: HDBC, expected: SQLAttrAccessMode, connection_info: ConnectionInfo
    ) -> None:
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrAccessMode)

        assert (
            driver_manager.sql_get_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrAccessMode = value_ptr.dereference()

        if connection_info.dbms_name in ("MySQL", "PostgreSQL"):
            # PostgreSQL and MySQL drivers do not support setting
            # this attribute after the connection is established.
            # SQLGetConnectAttrW just returns the default access mode.
            assert actual == SQLAttrAccessMode.SQL_MODE_READ_WRITE
        else:
            assert actual == expected

    @pytest.mark.parametrize("expected", list(SQLAttrAutocommit))
    def test_sql_attr_autocommit_after_connected(
        self,
        driver_manager: DriverManager,
        hdbc_rw: HDBC,
        expected: SQLAttrAutocommit,
    ) -> None:
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrAutocommit)

        assert (
            driver_manager.sql_get_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrAutocommit = value_ptr.dereference()

        assert actual == expected

    @pytest.mark.parametrize("expected", list(SQLAttrTrace))
    def test_sql_attr_trace_after_connected(
        self,
        driver_manager: DriverManager,
        hdbc_rw: HDBC,
        expected: SQLAttrTrace,
    ) -> None:
        assert (
            driver_manager.sql_set_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_TRACE,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrTrace)

        assert (
            driver_manager.sql_get_connect_attr_w(
                connection_handle=hdbc_rw,
                attribute=ConnectionAttribute.SQL_ATTR_TRACE,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrTrace = value_ptr.dereference()

        assert actual == expected


class TestSQLGetSetEnvAttr:
    @pytest.mark.parametrize("expected", list(SQLAttrConnectionPooling), ids=lambda x: x.name)
    def test_sql_attr_connection_pooling(
        self,
        driver_manager: DriverManager,
        henv_rw: HENV,
        expected: SQLAttrConnectionPooling,
    ) -> None:

        if expected is SQLAttrConnectionPooling.SQL_CP_DRIVER_AWARE:
            # SQL_CP_DRIVER_AWARE is only supported by the Windows Driver Manager.
            expected_sql_return = SQLReturn.SQL_ERROR if platform.system() != "Windows" else SQLReturn.SQL_SUCCESS
        else:
            expected_sql_return = SQLReturn.SQL_SUCCESS

        assert (
            driver_manager.sql_set_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_CONNECTION_POOLING,
                value=expected,
            )
            == expected_sql_return
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrConnectionPooling)

        assert (
            driver_manager.sql_get_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_CONNECTION_POOLING,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        if expected_sql_return == SQLReturn.SQL_SUCCESS:
            actual = value_ptr.dereference()

            assert actual == expected

    @pytest.mark.parametrize("expected", list(SQLAttrCPMatch))
    def test_sql_attr_cp_match(
        self,
        driver_manager: DriverManager,
        henv_rw: HENV,
        expected: SQLAttrCPMatch,
    ) -> None:

        assert (
            driver_manager.sql_set_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_CP_MATCH,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrCPMatch)

        assert (
            driver_manager.sql_get_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_CP_MATCH,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrCPMatch = value_ptr.dereference()

        assert actual == expected

    @pytest.mark.parametrize("expected", list(SQLAttrODBCVersion))
    def test_sql_attr_odbc_version(
        self,
        driver_manager: DriverManager,
        henv_rw: HENV,
        expected: SQLAttrODBCVersion,
    ) -> None:

        assert (
            driver_manager.sql_set_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_ODBC_VERSION,
                value=expected,
            )
            == SQLReturn.SQL_SUCCESS
        )

        value_ptr = SQLUIntegerEnumPointer(SQLAttrODBCVersion)

        assert (
            driver_manager.sql_get_env_attr(
                environment_handle=henv_rw,
                attribute=EnvironmentAttribute.SQL_ATTR_ODBC_VERSION,
                value_ptr=value_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        actual: SQLAttrODBCVersion = value_ptr.dereference()

        assert actual == expected


class TestSQLGetTypeInfoW:
    def test_sql_all_types(
        self, connection_info: ConnectionInfo, driver_manager: DriverManager, hstmt_ro: HSTMT
    ) -> None:

        assert (
            driver_manager.sql_get_type_info_w(
                statement_handle=hstmt_ro,
                data_type=SQLDataType.SQL_UNKNOWN_TYPE,
            )
            == SQLReturn.SQL_SUCCESS
        )

        results = get_result_set(driver_manager=driver_manager, statement_handle=hstmt_ro)

        assert driver_manager.sql_close_cursor(hstmt_ro) == SQLReturn.SQL_SUCCESS

        # Each row in the result set should have at least the 19 mandatory columns in the spec.
        # The spec allows for additional, driver-dependent columns to be provided.
        # So far, only SQL Server does so, with its "USERTYPE" column.
        assert all(len(row) >= 19 for row in results)
        for column_name in {
            "AUTO_UNIQUE_VALUE",
            "CASE_SENSITIVE",
            "COLUMN_SIZE",
            "CREATE_PARAMS",
            "DATA_TYPE",
            "FIXED_PREC_SCALE",
            "INTERVAL_PRECISION",
            "LITERAL_PREFIX",
            "LITERAL_SUFFIX",
            "LOCAL_TYPE_NAME",
            "MAXIMUM_SCALE",
            "MINIMUM_SCALE",
            "NULLABLE",
            "NUM_PREC_RADIX",
            "SEARCHABLE",
            # mysql-connector-odbc returns a SQL_DATATYPE column in the result set.
            # https://github.com/mysql/mysql-connector-odbc/pull/19
            "SQL_DATA_TYPE" if connection_info.dbms_name != "MySQL" else "SQL_DATATYPE",
            "SQL_DATETIME_SUB",
            "TYPE_NAME",
            "UNSIGNED_ATTRIBUTE",
        }:
            for row in results:
                assert column_name in row


class TestSQLNativeSQLW:
    def test_select_1(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        out_statement_text = SQLWCharBuffer(num_chars=100)
        out_statement_length_ptr = SQLIntegerPointer()

        assert (
            driver_manager.sql_native_sql_w(
                connection_handle=hdbc_ro,
                statement_text="select 1",
                out_statement_text=out_statement_text,
                out_statement_length_ptr=out_statement_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        assert out_statement_text.decode(num_chars=out_statement_length_ptr.dereference()) == "select 1"

    def test_microsoft_example(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:

        out_statement_text = SQLWCharBuffer(num_chars=100)
        out_statement_length_ptr = SQLIntegerPointer()

        assert (
            driver_manager.sql_native_sql_w(
                connection_handle=hdbc_ro,
                statement_text="SELECT {fn UCASE('hi')};",
                out_statement_text=out_statement_text,
                out_statement_length_ptr=out_statement_length_ptr,
            )
            == SQLReturn.SQL_SUCCESS
        )

        # SQLNativeSQL is supposed to return the translated SQL string.
        # However, no drivers seem to actually implement it, and just return a copy of the input string.
        # More details in the driver manager method.
        assert out_statement_text.decode(num_chars=out_statement_length_ptr.dereference()) == "SELECT {fn UCASE('hi')};"


class TestSQLRowCount:
    def test_insert_update_delete(
        self, driver_manager: DriverManager, hstmt_ro: HSTMT, connection_info: ConnectionInfo
    ) -> None:

        row_count_ptr = SQLLenPointer()

        # Create a table with one integer column,

        assert driver_manager.sql_exec_direct_w(
            hstmt_ro,
            "drop table if exists test_sql_row_count;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_NO_DATA)

        assert driver_manager.sql_exec_direct_w(
            hstmt_ro,
            "create table test_sql_row_count (id integer);",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_NO_DATA)

        assert driver_manager.sql_exec_direct_w(
            hstmt_ro, "insert into test_sql_row_count (id) values (1), (2), (3);"
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_NO_DATA)
        assert driver_manager.sql_row_count(hstmt_ro, row_count_ptr) == SQLReturn.SQL_SUCCESS
        assert row_count_ptr.dereference() == 3

        assert driver_manager.sql_exec_direct_w(hstmt_ro, "delete from  test_sql_row_count where id = 4;") in (
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
        )
        assert driver_manager.sql_row_count(hstmt_ro, row_count_ptr) == SQLReturn.SQL_SUCCESS
        assert row_count_ptr.dereference() == 0

        assert driver_manager.sql_exec_direct_w(
            hstmt_ro, "update test_sql_row_count set id = id * 2 where id > 2;"
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_NO_DATA)
        assert driver_manager.sql_row_count(hstmt_ro, row_count_ptr) == SQLReturn.SQL_SUCCESS
        assert row_count_ptr.dereference() == 1

        assert driver_manager.sql_exec_direct_w(hstmt_ro, "delete from test_sql_row_count where id = 6;") in (
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
        )
        assert driver_manager.sql_row_count(hstmt_ro, row_count_ptr) == SQLReturn.SQL_SUCCESS
        assert row_count_ptr.dereference() == 1

        assert driver_manager.sql_exec_direct_w(hstmt_ro, "delete from test_sql_row_count where id < 3;") in (
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
        )
        assert driver_manager.sql_row_count(hstmt_ro, row_count_ptr) == SQLReturn.SQL_SUCCESS
        assert row_count_ptr.dereference() == 2

        assert driver_manager.sql_exec_direct_w(
            hstmt_ro,
            "drop table test_sql_row_count;",
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_NO_DATA)
