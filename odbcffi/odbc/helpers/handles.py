"""Functions for ODBC SQLHANDLE handling logic."""

from collections.abc import Generator
from contextlib import contextmanager

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import (
    EnvironmentAttribute,
    HandleType,
    SQLAttrODBCVersion,
    SQLReturn,
)
from odbcffi.odbc.errors import ODBCError
from odbcffi.odbc.ffi import (
    HDBCPointer,
    HENVPointer,
)
from odbcffi.odbc.helpers.diagnostics import raise_odbc_error_from_diagnostics
from odbcffi.odbc.types import HDBC, HENV

__all__ = ["allocate_hdbc", "allocate_henv"]


@contextmanager
def allocate_henv(driver_manager: DriverManager) -> Generator[HENV]:
    """Context manager which provides access to and resource management of an ODBC environment handle (HENV).

    :param driver_manager: The driver manager with which to call SQLAllocHandle/SQLFreeHandle.
    :return: The allocated environment handle.
    :raises ODBCError: If an ODBC error occurred.
    """
    ptr = HENVPointer()

    sql_return = driver_manager.sql_alloc_handle(
        handle_type=HandleType.SQL_HANDLE_ENV,
        input_handle=None,
        output_handle_ptr=ptr,
    )

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            pass
        case SQLReturn.SQL_SUCCESS_WITH_INFO:
            raise NotImplementedError
        case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
            # No handle with which to gather diagnostic information
            # https://learn.microsoft.com/en-us/sql/odbc/reference/syntax/sqlallochandle-function#environment-handle-allocation-errors
            raise ODBCError(
                sql_state=None, native_error=None, return_code=sql_return, message_text="Failed to allocate HENV"
            )

    henv = ptr.dereference()

    sql_return = driver_manager.sql_set_env_attr(
        environment_handle=henv,
        attribute=EnvironmentAttribute.SQL_ATTR_ODBC_VERSION,
        value=SQLAttrODBCVersion.SQL_OV_ODBC3_80,
    )

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            pass
        case SQLReturn.SQL_SUCCESS_WITH_INFO:
            raise NotImplementedError
        case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
            raise_odbc_error_from_diagnostics(
                driver_manager=driver_manager,
                sql_return=sql_return,
                handle=henv,
                handle_type=HandleType.SQL_HANDLE_ENV,
            )

    yield henv

    sql_return = driver_manager.sql_free_handle(
        handle_type=HandleType.SQL_HANDLE_ENV,
        handle=henv,
    )

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            pass
        case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
            raise_odbc_error_from_diagnostics(
                driver_manager=driver_manager,
                sql_return=sql_return,
                handle=henv,
                handle_type=HandleType.SQL_HANDLE_ENV,
            )


@contextmanager
def allocate_hdbc(driver_manager: DriverManager, henv: HENV) -> Generator[HDBC]:
    """Context manager which provides access to and resource management of an ODBC connection handle (HDBC).

    :param driver_manager: The driver manager with which to call SQLAllocHandle/SQLFreeHandle.
    :param henv: The HENV environment handle to associate the connection with.
    :return: The allocated connection handle.
    :raises ODBCError: If an ODBC error occurred.
    """
    ptr = HDBCPointer()

    sql_return = driver_manager.sql_alloc_handle(
        handle_type=HandleType.SQL_HANDLE_DBC,
        input_handle=henv,
        output_handle_ptr=ptr,
    )

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            pass
        case SQLReturn.SQL_SUCCESS_WITH_INFO:
            raise NotImplementedError
        case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
            raise_odbc_error_from_diagnostics(
                driver_manager=driver_manager,
                sql_return=sql_return,
                handle=henv,
                handle_type=HandleType.SQL_HANDLE_ENV,
            )

    hdbc = ptr.dereference()

    yield hdbc

    sql_return = driver_manager.sql_free_handle(
        handle_type=HandleType.SQL_HANDLE_DBC,
        handle=hdbc,
    )

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            pass
        case SQLReturn.SQL_INVALID_HANDLE | SQLReturn.SQL_ERROR:
            raise_odbc_error_from_diagnostics(
                driver_manager=driver_manager,
                sql_return=sql_return,
                handle=hdbc,
                handle_type=HandleType.SQL_HANDLE_DBC,
            )
