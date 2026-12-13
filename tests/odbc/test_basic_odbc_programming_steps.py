from typing import Literal

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import (
    ConnectionAttribute,
    EnvironmentAttribute,
    HandleType,
    InfoType,
    SQLAttrAutocommit,
    SQLAttrODBCVersion,
    SQLReturn,
    SQLUnion,
)
from odbcffi.odbc.ffi import (
    HDBCPointer,
    HENVPointer,
    HSTMTPointer,
    SQLSmallIntPointer,
    SQLUIntegerBitmaskPointer,
    SQLWCharBooleanBuffer,
    SQLWCharBuffer,
)
from odbcffi.odbc.helpers.diagnostics import raise_odbc_error_from_diagnostics


def test_basic_odbc_programming_steps(driver_manager: DriverManager, connection_string: str) -> None:
    """Loosely based on https://learn.microsoft.com/en-us/sql/odbc/reference/develop-app/basic-odbc-application-steps"""
    # Step 1: Connect to the Data Source
    #
    # The first step in any application is to connect to the data source.
    #
    # The first step in connecting to the data source is to load the Driver
    # Manager and allocate the environment handle with SQLAllocHandle.

    ret: SQLReturn

    henv_ptr = HENVPointer()
    ret = driver_manager.sql_alloc_handle(HandleType.SQL_HANDLE_ENV, None, henv_ptr)
    assert ret in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO)
    henv = henv_ptr.dereference()

    # The application then registers the version of ODBC to which it
    # conforms by calling SQLSetEnvAttr with the SQL_ATTR_APP_ODBC_VER
    # environment attribute.
    ret = driver_manager.sql_set_env_attr(
        henv, EnvironmentAttribute.SQL_ATTR_ODBC_VERSION, SQLAttrODBCVersion.SQL_OV_ODBC3
    )
    assert ret in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO)

    # Next, the application allocates a connection handle with
    # SQLAllocHandle and connects to the data source with SQLConnect,
    # SQLDriverConnect, or SQLBrowseConnect.
    hdbc_ptr = HDBCPointer()
    ret = driver_manager.sql_alloc_handle(HandleType.SQL_HANDLE_DBC, henv, hdbc_ptr)
    assert ret in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO)
    hdbc = hdbc_ptr.dereference()

    ret = driver_manager.sql_driver_connect_w(hdbc, connection_string)
    if ret in (SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE):
        raise_odbc_error_from_diagnostics(driver_manager, ret, hdbc, HandleType.SQL_HANDLE_DBC)

    # The application then sets any connection attributes, such as
    # whether to manually commit transactions.
    ret = driver_manager.sql_set_connect_attr_w(
        hdbc, ConnectionAttribute.SQL_ATTR_AUTOCOMMIT, SQLAttrAutocommit.SQL_AUTOCOMMIT_ON
    )
    assert ret in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO)

    # Step 2: Initialize the Application
    #
    # The second step is to initialize the application. Exactly what
    # is done here varies with the application.

    # At this point, it is common to use SQLGetInfo to discover the
    # capabilities of the driver.

    str_len_ptr = SQLSmallIntPointer()

    sql_union_ptr: SQLUIntegerBitmaskPointer[SQLUnion] = SQLUIntegerBitmaskPointer(SQLUnion)
    ret = driver_manager.sql_get_info_w(hdbc, InfoType.SQL_UNION, sql_union_ptr)
    assert ret in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO)
    sql_union: SQLUnion = sql_union_ptr.dereference()
    assert sql_union & SQLUnion.SQL_U_UNION_ALL != 0

    sql_column_alias_ptr: SQLWCharBooleanBuffer = SQLWCharBooleanBuffer()
    ret = driver_manager.sql_get_info_w(hdbc, InfoType.SQL_COLUMN_ALIAS, sql_column_alias_ptr, str_len_ptr)
    assert ret == SQLReturn.SQL_SUCCESS
    sql_column_alias: Literal["Y", "N"] = sql_column_alias_ptr.decode(num_bytes=str_len_ptr.dereference())
    assert sql_column_alias == "Y"

    table_term_ptr = SQLWCharBuffer(num_chars=20)
    ret = driver_manager.sql_get_info_w(hdbc, InfoType.SQL_TABLE_TERM, table_term_ptr, str_len_ptr)
    assert ret == SQLReturn.SQL_SUCCESS
    table_term = table_term_ptr.decode(num_bytes=str_len_ptr.dereference())
    assert table_term == "table"

    # All applications need to allocate a statement handle with
    # SQLAllocHandle, and many applications set statement attributes,
    # such as the cursor type, with SQLSetStmtAttr.

    hstmt_ptr = HSTMTPointer()
    ret = driver_manager.sql_alloc_handle(HandleType.SQL_HANDLE_STMT, hdbc, hstmt_ptr)
    assert ret == SQLReturn.SQL_SUCCESS
    hstmt = hstmt_ptr.dereference()

    # TODO: Finish writing this test

    assert driver_manager.sql_free_handle(HandleType.SQL_HANDLE_STMT, hstmt) == SQLReturn.SQL_SUCCESS
    assert driver_manager.sql_disconnect(hdbc) == SQLReturn.SQL_SUCCESS
    assert driver_manager.sql_free_handle(HandleType.SQL_HANDLE_DBC, hdbc) == SQLReturn.SQL_SUCCESS
    assert driver_manager.sql_free_handle(HandleType.SQL_HANDLE_ENV, henv) == SQLReturn.SQL_SUCCESS
