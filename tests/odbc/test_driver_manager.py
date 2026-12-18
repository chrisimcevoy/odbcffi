import platform
from typing import TYPE_CHECKING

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
