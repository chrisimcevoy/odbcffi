"""Python abstractions over foreign function calls to ODBC driver manager libraries."""

from __future__ import annotations

import logging
import platform
from typing import TYPE_CHECKING, Any, Final, Literal, overload

from .enums import *
from .ffi import (
    FFI,
    SQLCharBuffer,
    SQLUSmallIntArray,
    SQLWCharSQLStateBuffer,
    encode_sqlwchar_buffer,
)

if TYPE_CHECKING:
    from enum import IntEnum
    from typing import Self

    from .ffi import (
        Pointer,
        SQLIntegerBitmaskPointer,
        SQLIntegerPointer,
        SQLLenPointer,
        SQLSmallIntEnumPointer,
        SQLSmallIntPointer,
        SQLUIntegerBitmaskPointer,
        SQLUIntegerEnumPointer,
        SQLUIntegerPointer,
        SQLULenPointer,
        SQLUSmallIntEnumPointer,
        SQLUSmallIntPointer,
        SQLWCharBooleanBuffer,
        SQLWCharBuffer,
        SQLWCharStrEnumBuffer,
    )
    from .types import HDBC, HDESC, HENV, HSTMT

__all__ = ["DriverManager"]

logger = logging.getLogger(__name__)


SQL_NTS: Final = -3
SQL_API_ODBC3_ALL_FUNCTIONS_SIZE: Final = 250

DM_LIB_NAMES_MACOS_UNIXODBC = ["libodbc.dylib"]
DM_LIB_NAMES_MACOS_IODBC = ["libiodbc.dylib"]
DM_LIB_NAMES_MACOS = DM_LIB_NAMES_MACOS_UNIXODBC + DM_LIB_NAMES_MACOS_IODBC
DM_LIB_NAMES_NIX_UNIXODBC = [
    "libodbc.so.2",
    "libodbc.so",
]

DM_LIB_NAMES_NIX_IODBC = [
    "libiodbc.so.2",
    "libiodbc.so",
]
DM_LIB_NAMES_NIX = DM_LIB_NAMES_NIX_UNIXODBC + DM_LIB_NAMES_NIX_IODBC
DM_LIB_NAMES_WIN = ["odbc32.dll"]
DM_LIB_NAMES = DM_LIB_NAMES_WIN + DM_LIB_NAMES_MACOS + DM_LIB_NAMES_NIX

DM_LIB_NAMES_UNIXODBC = DM_LIB_NAMES_MACOS_UNIXODBC + DM_LIB_NAMES_NIX_UNIXODBC
DM_LIB_NAMES_IODBC = DM_LIB_NAMES_MACOS_IODBC + DM_LIB_NAMES_NIX_IODBC


class DriverManager:
    """Represents an ODBC Driver Manager installed on the host system.

    This class is an abstraction over an ODBC driver manager, providing a Python interface which encapsulates the use of
    cffi for foreign function calls.
    """

    def __init__(self, driver_manager_lib_name: str) -> None:
        """Initialise the DriverManager instance.

        :param driver_manager_lib_name: The name of the ODBC driver manager library.
        """
        # TODO: Allow pathlib.Path arg, and handle driver_manager_type detection where there are path separators.
        self._lib = FFI.dlopen(driver_manager_lib_name)

    @classmethod
    def autoload(cls) -> Self:
        """Create an instance of DriverManager using the first ODBC driver manager detected on the host.

        :return: An instance of DriverManager.
        :raise FileNotFoundError: No driver manager library was auto-detected on the host system.
        """
        last_err: OSError | None = None

        os_family = platform.system()

        if os_family == "Darwin":
            names = DM_LIB_NAMES_MACOS
        elif os_family == "Windows":
            names = DM_LIB_NAMES_WIN
        elif os_family == "Linux":
            names = DM_LIB_NAMES_NIX
        else:
            names = DM_LIB_NAMES

        for name in names:
            try:
                dm = cls(driver_manager_lib_name=name)
                return dm
            except OSError as e:
                last_err = e
        raise FileNotFoundError(
            "Could not load an ODBC driver manager library. Tried: "
            + ", ".join(names)
            + (f"\nLast error: {last_err}" if last_err else "")
        )

    @overload
    def sql_alloc_handle(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_ENV],
        input_handle: None,
        output_handle_ptr: Pointer[HENV],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_INVALID_HANDLE, SQLReturn.SQL_ERROR
    ]: ...

    @overload
    def sql_alloc_handle(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_DBC],
        input_handle: HENV,
        output_handle_ptr: Pointer[HDBC],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_INVALID_HANDLE, SQLReturn.SQL_ERROR
    ]: ...

    @overload
    def sql_alloc_handle(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_STMT],
        input_handle: HDBC,
        output_handle_ptr: Pointer[HSTMT],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_INVALID_HANDLE, SQLReturn.SQL_ERROR
    ]: ...

    @overload
    def sql_alloc_handle(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_DESC],
        input_handle: HDBC,
        output_handle_ptr: Pointer[HDESC],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_INVALID_HANDLE, SQLReturn.SQL_ERROR
    ]: ...

    def sql_alloc_handle(
        self,
        handle_type: HandleType,
        input_handle: HENV | HDBC | None,
        output_handle_ptr: Pointer[HENV] | Pointer[HDBC] | Pointer[HSTMT] | Pointer[HDESC],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_INVALID_HANDLE, SQLReturn.SQL_ERROR
    ]:
        """Allocate an environment, connection, statement, or descriptor handle.

        Environments do not have a parent as they are uppermost in the ODBC handle hierarchy.

        All other handle types have a "parent" handle which must be allocated in advance, and passed to this function
        when the child is being allocated.

        :param handle_type: The type of handle to allocate.
        :param input_handle: The parent handle, if applicable.
        :param output_handle_ptr: A pointer to the created handle. If the return SQLReturn indicated success, the handle
            may be accessed by calling ``.dereference()`` on this object.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLAllocHandle(
                handle_type,
                input_handle if input_handle is not None else FFI.NULL,
                output_handle_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_ERROR,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLAllocHandle: {sql_return.name}")

        return sql_return

    def sql_close_cursor(
        self, statement_handle: HSTMT
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_ERROR,
    ]:
        """Close a cursor that has been opened on a statement and discard pending results.

        SQLCloseCursor is the ODBC 3.x successor to calling SQLFreeStmt with SQL_CLOSE.

        Both achieve the same result on the happy path, specifically closing the active cursor associated with the
        statement and discarding any results.

        The difference is that, unlike the SQLFreeStmt approach, SQLCloseCursor returns SQL_ERROR (that is to say,
        raises ODBCError in Python) if no active cursor exists.

        Given that cursors are often created implicitly when a SQL statement is executed, it will be challenging to
        anticipate when this method will raise unless the programmer has prior knowledge of whether the SQL being
        executed will produce a result set.

        If the SQL statement being executed is unknown to the programmer, it may be preferable to call SQLFreeStmt with
        SQL_CLOSE.

        :param statement_handle: Statement handle.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(self._lib.SQLCloseCursor(statement_handle))

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_ERROR,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLCloseCursor: {sql_return.name}")

        return sql_return

    def sql_describe_col_w(
        self,
        statement_handle: HSTMT,
        column_number: int,
        column_name: SQLWCharBuffer,
        name_length_ptr: SQLSmallIntPointer,
        data_type_ptr: SQLSmallIntEnumPointer[SQLDataType],
        column_size_ptr: SQLULenPointer,
        decimal_digits_ptr: SQLSmallIntPointer,
        nullable_ptr: SQLSmallIntEnumPointer[Nullable],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Return the result descriptor for one column in the result set.

        A result descriptor contains the column name, type, column size, decimal digits, and nullability of the column.

        This information also is available in the fields of the IRD.

        :param statement_handle: Statement handle.
        :param column_number: Column number of result data, ordered sequentially in increasing column order, starting at
            1. The ColumnNumber argument can also be set to 0 to describe the bookmark column.
        :param column_name: Pointer to a null-terminated buffer in which to return the column name. This value is read
            from the SQL_DESC_NAME field of the IRD. If the column is unnamed or the column name cannot be determined,
            the driver returns an empty string.
        :param name_length_ptr: Pointer to a buffer in which to return the total number of characters (excluding the
            null termination) available to return in *ColumnName. If the number of characters available to return is
            greater than or equal to BufferLength, the column name in *ColumnName is truncated to BufferLength minus
            the length of a null-termination character.
        :param data_type_ptr: Pointer to a buffer in which to return the SQL data type of the column. This value is
            read from the SQL_DESC_CONCISE_TYPE field of the IRD. If the data type cannot be determined, the driver
            returns SQL_UNKNOWN_TYPE.
        :param column_size_ptr: Pointer to a buffer in which to return the size (in characters) of the column on the
            data source. If the column size cannot be determined, the driver returns 0.
        :param decimal_digits_ptr: Pointer to a buffer in which to return the number of decimal digits of the column on
            the data source. If the number of decimal digits cannot be determined or is not applicable, the driver
            returns 0.
        :param nullable_ptr: Pointer to a buffer in which to return a value that indicates whether the column allows
            NULL values. This value is read from the SQL_DESC_NULLABLE field of the IRD.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLDescribeColW(
                statement_handle,
                column_number,
                column_name.cdata,
                len(column_name.cdata),  # BufferLength: Length of the *ColumnName buffer, in characters.
                name_length_ptr.cdata,
                data_type_ptr.cdata,
                column_size_ptr.cdata,
                decimal_digits_ptr.cdata,
                nullable_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLDescribeColW: {sql_return.name}")

        return sql_return

    def sql_disconnect(
        self, connection_handle: HDBC
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Close the connection associated with a specific connection handle.

        :param connection_handle: The connection handle.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(self._lib.SQLDisconnect(connection_handle))

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLDisconnect: {sql_return.name}")

        return sql_return

    def sql_driver_connect_w(
        self,
        connection_handle: HDBC,
        in_connection_str: str,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Connect to a database using a connection string.

        SQLDriverConnect is an alternative to SQLConnect. It supports data sources that require more connection
        information than the three arguments in SQLConnect, dialog boxes to prompt the user for all connection
        information, and data sources that are not defined in the system information.

        :param connection_handle: The ODBC connection handle (HDBC).
        :param in_connection_str: An ODBC connection string. For syntax details, see https://learn.microsoft.com/en-
            us/sql/odbc/reference/syntax/sqldriverconnect-function#comments
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        # TODO: Do we want to expose e.g. WindowHandle, OutConnectionString...?
        sql_return = SQLReturn(
            self._lib.SQLDriverConnectW(
                connection_handle,
                FFI.NULL,  # WindowHandle
                encode_sqlwchar_buffer(in_connection_str),
                SQL_NTS,  # StringLength1: null-terminated
                FFI.NULL,  # OutConnectionString
                0,  # BufferLength (for OutConnectionString)
                FFI.NULL,  # StringLength2Ptr
                int(DriverCompletion.SQL_DRIVER_NOPROMPT),
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLDriverConnectW: {sql_return.name}")

        return sql_return

    def sql_drivers_w(
        self,
        environment_handle: HENV,
        direction: FetchDirection,
        driver_description: SQLWCharBuffer,
        description_length_ptr: SQLSmallIntPointer,
        driver_attributes: SQLWCharBuffer,
        attributes_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        r"""SQLDrivers lists driver descriptions and driver attribute keywords.

        This function is implemented only by the Driver Manager.

        SQLDrivers returns the driver description in the *DriverDescription buffer. It returns additional information
        about the driver in the *DriverAttributes buffer as a list of keyword-value pairs. All keywords listed in the
        system information for drivers will be returned for all drivers, except for CreateDSN, which is used to prompt
        creation of data sources and therefore is optional. Each pair is terminated with a null byte, and the complete
        list is terminated with a null byte (that is, two null bytes mark the end of the list). For example, a
        file-based driver using C syntax might return the following list of attributes ("\0" represents a null
        character):

        ``FileUsage=1\0FileExtns=*.dbf\0\0``

        If *DriverAttributes is not large enough to hold the entire list, the list is truncated, SQLDrivers returns
        SQLSTATE 01004 (Data truncated), and the length of the list (excluding the final null-termination byte) is
        returned in *AttributesLengthPtr.

        Driver attribute keywords are added from the system information when the driver is installed.

        An application can call SQLDrivers multiple times to retrieve all driver descriptions. The Driver Manager
        retrieves this information from the system information. When there are no more driver descriptions, SQLDrivers
        returns SQL_NO_DATA. If SQLDrivers is called with SQL_FETCH_NEXT immediately after it returns SQL_NO_DATA, it
        returns the first driver description.

        If SQL_FETCH_NEXT is passed to SQLDrivers the very first time it is called, SQLDrivers returns the first data
        source name.

        Because SQLDrivers is implemented in the Driver Manager, it is supported for all drivers regardless of a
        particular driver's standards compliance.

        :param environment_handle: [Input] Environment handle.
        :param direction: [Input] Determines whether the Driver Manager fetches the next driver description in the list
            (SQL_FETCH_NEXT) or whether the search starts from the beginning of the list (SQL_FETCH_FIRST).
        :param driver_description: [Output] Pointer to a buffer in which to return the driver description.
        :param description_length_ptr: [Output] Pointer to a buffer in which to return the total number of characters
            (excluding the null-termination character) available to return in *DriverDescription. If the number of
            characters available to return is greater than or equal to BufferLength1, the driver description in
            *DriverDescription is truncated to BufferLength1 minus the length of a null-termination character.
        :param driver_attributes: [Output] Pointer to a buffer in which to return the list of driver attribute value
            pairs.
        :param attributes_length_ptr: [Output] Pointer to a buffer in which to return the total number of bytes
            (excluding the null-termination byte) available to return in *DriverAttributes. If the number of bytes
            available to return is greater than or equal to BufferLength2, the list of attribute value pairs in
            *DriverAttributes is truncated to BufferLength2 minus the length of the null-termination character.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLDriversW(
                environment_handle,
                direction,
                driver_description.cdata,
                len(driver_description.cdata),  # BufferLength1
                description_length_ptr.cdata,
                driver_attributes.cdata,
                len(driver_attributes.cdata),  # BufferLength2
                attributes_length_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLDriversW: {sql_return.name}")

        return sql_return

    @overload
    def sql_end_tran(
        self, handle_type: Literal[HandleType.SQL_HANDLE_ENV], handle: HENV, completion_type: TransactionCompletionType
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]: ...

    @overload
    def sql_end_tran(
        self, handle_type: Literal[HandleType.SQL_HANDLE_DBC], handle: HDBC, completion_type: TransactionCompletionType
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]: ...

    def sql_end_tran(
        self, handle_type: HandleType, handle: HDBC | HENV, completion_type: TransactionCompletionType
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Request a commit or rollback operation for all active operations associated with a connection.

        SQLEndTran Can also request that a commit or rollback operation be performed for all active connections
        associated with an environment. Connections that are not in a connected state do not affect the transaction.

        :param handle_type: Handle type identifier. Contains either SQL_HANDLE_ENV (if Handle is an environment handle)
            or SQL_HANDLE_DBC (if Handle is a connection handle).
        :param handle: The handle, of the type indicated by HandleType, indicating the scope of the transaction.
        :param completion_type: The type of completion to request; either a commit or a rollback.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLEndTran(
                handle_type,
                handle,
                completion_type,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLEndTran: {sql_return.name}")

        return sql_return

    def sql_exec_direct_w(self, statement_handle: HSTMT, statement_text: str) -> SQLReturn:
        """Execute a preparable statement.

        SQLExecDirect is the fastest way to submit a SQL statement for one-time execution.

        If executing a statement more than once, prepared execution using SQLPrepare/SQLExecute is preferable.

        SQLExecDirect uses the current values of any parameters if they exist in the statement.

        :param statement_handle: Statement handle.
        :param statement_text: SQL Statement to be executed.
        :return: A SQLReturn value indicating the status of the call.
        """
        buffer = encode_sqlwchar_buffer(statement_text)

        return SQLReturn(
            self._lib.SQLExecDirectW(
                statement_handle,
                buffer,
                len(buffer),
            )
        )

    def sql_fetch(
        self, statement_handle: HSTMT
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Fetch the next rowset of data from the result set, and write data for any bound columns.

        This method should only be called after a call that creates a result set and before the cursor over that result
        set is closed.

        When the result set is created, the cursor is positioned before the start of the result set. SQLFetch fetches
        the next rowset. It is equivalent to calling SQLFetchScroll with FetchOrientation set to SQL_FETCH_NEXT.

        Calls to SQLFetch can be mixed with calls to SQLFetchScroll but cannot be mixed with calls to SQLExtendedFetch.

        :param statement_handle: Statement handle.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(self._lib.SQLFetch(statement_handle))

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLFetch: {sql_return.name}")

        return sql_return

    @overload
    def sql_free_handle(
        self, handle_type: Literal[HandleType.SQL_HANDLE_ENV], handle: HENV
    ) -> Literal[SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE]: ...

    @overload
    def sql_free_handle(
        self, handle_type: Literal[HandleType.SQL_HANDLE_DBC], handle: HDBC
    ) -> Literal[SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE]: ...

    @overload
    def sql_free_handle(
        self, handle_type: Literal[HandleType.SQL_HANDLE_STMT], handle: HSTMT
    ) -> Literal[SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE]: ...

    @overload
    def sql_free_handle(
        self, handle_type: Literal[HandleType.SQL_HANDLE_DESC], handle: HDESC
    ) -> Literal[SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE]: ...

    def sql_free_handle(
        self, handle_type: HandleType, handle: HENV | HDBC | HSTMT | HDESC
    ) -> Literal[SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE]:
        """Free resources associated with a specific environment, connection, statement, or descriptor handle.

        :param handle_type: The type of handle to free.
        :param handle: The handle to free.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(self._lib.SQLFreeHandle(handle_type, handle))

        if sql_return not in {SQLReturn.SQL_SUCCESS, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE}:
            raise RuntimeError(f"Unexpected SQLReturn for SQLFreeHandle: {sql_return.name}")

        return sql_return

    @overload
    def sql_get_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_ACCESS_MODE],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrAccessMode],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_AUTOCOMMIT],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrAutocommit],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_TRACE],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrTrace],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    def sql_get_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: ConnectionAttribute,
        value_ptr: Pointer[Any],
        string_length_ptr: SQLIntegerPointer | None = None,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Get the value of a connection attribute.

        This method calls SQLGetConnectAttrW in the driver manager, which returns the current setting of a connection
        attribute.

        :param connection_handle: Connection handle.
        :param attribute: Attribute to retrieve.
        :param value_ptr: A pointer to memory in which to return the current value of the attribute specified by
            Attribute. For integer-type attributes, some drivers may only write the lower 32-bit or 16-bit of a buffer
            and leave the higher-order bit unchanged. Therefore, applications should use a buffer of SQLULEN and
            initialize the value to 0 before calling this function.
        :param string_length_ptr: A pointer to a buffer in which to return the total number of bytes (excluding the
            null-termination character) available to return in *ValuePtr. If the attribute value is a character string
            and the number of bytes available to return is greater than BufferLength minus the length of the null-
            termination character, the data in *ValuePtr is truncated to BufferLength minus the length of the null-
            termination character and is null-terminated by the driver.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLGetConnectAttrW(
                connection_handle,
                attribute,
                value_ptr.cdata,
                FFI.sizeof(value_ptr.cdata),
                string_length_ptr.cdata if string_length_ptr is not None else FFI.NULL,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLGetConnectAttrW: {sql_return.name}")

        return sql_return

    def sql_get_data(
        self,
        statement_handle: HSTMT,
        col_or_param_num: int,
        target_type: CDataType,
        target_value_ptr: Pointer[Any] | SQLWCharBuffer | SQLCharBuffer,
        str_len_or_ind_ptr: SQLLenPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_STILL_EXECUTING,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Retrieve data for a single column in the result set.

        SQLGetData can be called only after one or more rows have been fetched from the result set by SQLFetch,
        SQLFetchScroll, or SQLExtendedFetch. If variable-length data is too large to be returned in a single call to
        SQLGetData (due to a limitation in the application), SQLGetData can retrieve it in parts. It is possible to bind
        some columns in a row and call SQLGetData for others, although this is subject to some restrictions.

        Can retrieve data for a single parameter after SQLParamData returns SQL_PARAM_DATA_AVAILABLE. It can be called
        multiple times to retrieve variable-length data in parts.

        :param statement_handle: Statement handle.
        :param col_or_param_num: For retrieving column data, it is the number of the column for which to return data.
            Result set columns are numbered in increasing column order starting at 1. The bookmark column is column
            number 0; this can be specified only if bookmarks are enabled. For retrieving parameter data, it is the
            ordinal of the parameter, which starts at 1.
        :param target_type: The type identifier of the C data type of the *TargetValuePtr buffer. If TargetType is
            SQL_ARD_TYPE, the driver uses the type identifier specified in the SQL_DESC_CONCISE_TYPE field of the ARD.
            If TargetType is SQL_APD_TYPE, SQLGetData will use the same C data type that was specified in
            SQLBindParameter. Otherwise, the C data type specified in SQLGetData overrides the C data type specified in
            SQLBindParameter. If it is SQL_C_DEFAULT, the driver selects the default C data type based on the SQL data
            type of the source. You can also specify an extended C data type.
        :param target_value_ptr: Pointer to the buffer in which to return the data.
        :param str_len_or_ind_ptr: Pointer to the buffer in which to return the length or indicator value; One of
            SQL_NO_TOTAL, SQL_NULL_DATA, or the length of the data available to return.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        # Refer to the table on the following page:
        # https://learn.microsoft.com/en-us/sql/odbc/reference/appendixes/c-data-types

        sql_return = SQLReturn(
            self._lib.SQLGetData(
                statement_handle,
                col_or_param_num,
                target_type,
                target_value_ptr.cdata,
                FFI.sizeof(target_value_ptr.cdata),
                str_len_or_ind_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_STILL_EXECUTING,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLGetData: {sql_return.name}")

        return sql_return

    @overload
    def sql_get_diag_rec_w(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_ENV],
        handle: HENV,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_diag_rec_w(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_DBC],
        handle: HDBC,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_diag_rec_w(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_STMT],
        handle: HSTMT,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_diag_rec_w(
        self,
        handle_type: Literal[HandleType.SQL_HANDLE_DESC],
        handle: HDESC,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_diag_rec_w(
        self,
        handle_type: HandleType,
        handle: HENV | HDBC | HSTMT | HDESC,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    def sql_get_diag_rec_w(
        self,
        handle_type: HandleType,
        handle: HENV | HDBC | HSTMT | HDESC,
        rec_number: int,
        sql_state: SQLWCharSQLStateBuffer,
        native_error_ptr: SQLIntegerPointer,
        message_text: SQLWCharBuffer,
        text_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Get diagnostic information by calling SQLGetDiagRecW.

        SQLGetDiagRecW returns the current values of multiple fields of a diagnostic record that contains error,
        warning, and status information. Unlike SQLGetDiagField, which returns one diagnostic field per call,
        SQLGetDiagRecW returns several commonly used fields of a diagnostic record, including the SQLSTATE, the native
        error code, and the diagnostic message text.

        :param handle_type: A handle type identifier that describes the type of handle for which diagnostics are
            required.
        :param handle: A handle for the diagnostic data structure, of the type indicated by HandleType. If HandleType is
            SQL_HANDLE_ENV, Handle can be either a shared or an unshared environment.
        :param rec_number: Indicates the status record from which the application seeks information. Status records are
            numbered from 1.
        :param sql_state: Pointer to a buffer in which to return a five-character SQLSTATE code (and terminating NULL)
            for the diagnostic record RecNumber. The first two characters indicate the class; the next three indicate
            the subclass. This information is contained in the SQL_DIAG_SQLSTATE diagnostic field.
        :param native_error_ptr: Pointer to a buffer in which to return the native error code, specific to the data
            source. This information is contained in the SQL_DIAG_NATIVE diagnostic field.
        :param message_text: Pointer to a buffer in which to return the diagnostic message text string. This information
            is contained in the SQL_DIAG_MESSAGE_TEXT diagnostic field.
        :param text_length_ptr: Pointer to a buffer in which to return the total number of characters (excluding the
            number of characters required for the null-termination character) available to return in *MessageText. If
            the number of characters available to return is greater than BufferLength, the diagnostic message text in
            *MessageText is truncated to BufferLength minus the length of a null-termination character.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLGetDiagRecW(
                handle_type,
                handle,
                rec_number,
                sql_state.cdata,
                native_error_ptr.cdata,
                message_text.cdata,
                len(message_text.cdata),
                text_length_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn value for SQLGetDiagRecW: {sql_return.name}")

        return sql_return

    @overload
    def sql_get_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_CONNECTION_POOLING],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrConnectionPooling],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_ODBC_VERSION],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrODBCVersion],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_CP_MATCH],
        value_ptr: SQLUIntegerEnumPointer[SQLAttrCPMatch],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    def sql_get_env_attr(
        self,
        environment_handle: HENV,
        attribute: EnvironmentAttribute,
        value_ptr: Pointer[Any],
        string_length_ptr: SQLIntegerPointer | None = None,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_NO_DATA,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Get the value of an environment attribute.

        This method calls SQLGetEnvAttr in the driver manager, which returns the current setting of an environment
        attribute.

        :param environment_handle: Environment handle.
        :param attribute: The attribute to retrieve.
        :param value_ptr: Pointer to a buffer in which to return the current value of the attribute specified by
            ``attribute``.
        :param string_length_ptr: A pointer to a buffer in which to return the total number of bytes (excluding the
            null-termination character) available to return in *ValuePtr. If the attribute value is a character string
            and the number of bytes available to return is greater than or equal to BufferLength, the data in *ValuePtr
            is truncated to BufferLength minus the length of a null-termination character and is null-terminated by the
            driver.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLGetEnvAttr(
                environment_handle,
                attribute,
                value_ptr.cdata,
                FFI.sizeof(value_ptr.cdata),
                string_length_ptr.cdata if string_length_ptr is not None else FFI.NULL,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_NO_DATA,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLGetEnvAttr: {sql_return.name}")

        return sql_return

    @overload
    def sql_get_functions(
        self,
        connection_handle: HDBC,
        function_id: Literal[SQLApi.SQL_API_ALL_FUNCTIONS, SQLApi.SQL_API_ODBC3_ALL_FUNCTIONS],
        supported_ptr: SQLUSmallIntArray,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_functions(
        self,
        connection_handle: HDBC,
        function_id: SQLApi,
        supported_ptr: SQLUSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    def sql_get_functions(
        self,
        connection_handle: HDBC,
        function_id: SQLApi,
        supported_ptr: SQLUSmallIntArray | SQLUSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Return information about which ODBC functions a driver supports.

        Support for individual ODBC functions can be determined by passing the relevant SQLApi enum to this function,
        in which case the return value will be either 0 (false) or 1 (true).

        There are two special SQLApi enums which determine support for "all" functions at the same time. They both cause
        this method to return a collection of integers, but the semantics around the return values are different.

        The first of these special SQLApi enums is SQL_API_ALL_FUNCTIONS, which is the ODBC 2.x method of determining
        support for all ODBC functions. When passed to this method, the return value is a collection of 100 integers,
        with each element in the collection being either 0 (false) or 1 (true). By indexing into the collection, where
        the index is the numerical value of a SQLApi enum representing an individual function, the element at that
        index location determines whether that particular SQLApi is supported.

        The ODBC 2.x approach worked, but it had limitations. Several functions have numerical identifiers which exceed
        the bounds of that collection, and it could not represent whether they were supported or not.

        The ODBC 3.x equivalent is SQL_API_ODBC3_ALL_FUNCTIONS, which again results in a return value of an int
        collection. However, this time, the size of the collection is 250 (SQL_API_ODBC3_ALL_FUNCTIONS_SIZE) elements,
        and rather than being a simple array of zeros and ones, it is a 4000-bit bitmap.

        To determine support for individual functions using that bitmap, C programmers use a SQL_FUNC_EXISTS macro,
        passing in the bitmap and the numerical identifier of the function they are interested in. In odbcffi, use the
        equivalent `DriverManager.sql_func_exists` classmethod. Note that `sql_func_exists` returns a bool.

        :param connection_handle: Connection handle.
        :param function_id: The identifier of an ODBC function, or the special values SQL_API_ALL_FUNCTIONS or
            SQL_API_ODBC3_ALL_FUNCTIONS.
        :param supported_ptr: If FunctionId identifies a single ODBC function, SupportedPtr points to a single
            SQLUSMALLINT value that is SQL_TRUE if the specified function is supported by the driver, and SQL_FALSE if
            it is not supported. If FunctionId is SQL_API_ODBC3_ALL_FUNCTIONS, SupportedPtr points to a SQLSMALLINT
            array with a number of elements equal to SQL_API_ODBC3_ALL_FUNCTIONS_SIZE. This array is treated by the
            Driver Manager as a 4,000-bit bitmap that can be used to determine whether an ODBC 3*.x* or earlier function
            is supported. The SQL_FUNC_EXISTS macro is called to determine function support. (See "Comments.") An ODBC
            3*.x* application can call SQLGetFunctions with SQL_API_ODBC3_ALL_FUNCTIONS against either an ODBC 3*.x* or
            ODBC 2*.x* driver. If FunctionId is SQL_API_ALL_FUNCTIONS, SupportedPtr points to an SQLUSMALLINT array of
            100 elements. The array is indexed by #define values used by FunctionId to identify each ODBC function; some
            elements of the array are unused and reserved for future use. An element is SQL_TRUE if it identifies an
            ODBC 2*.x* or earlier function supported by the driver. It is SQL_FALSE if it identifies an ODBC function
            not supported by the driver or does not identify an ODBC function. The arrays returned in *SupportedPtr use
            zero-based indexing.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        :raise ValueError: The length of the SQLUSMALLINT array was incorrect when SQL_API_ALL_FUNCTIONS or
            SQL_API_ODBC3_ALL_FUNCTIONS was requested.
        """
        if isinstance(supported_ptr, SQLUSmallIntArray):
            if function_id == SQLApi.SQL_API_ALL_FUNCTIONS and len(supported_ptr.cdata) != 100:
                raise ValueError("Array length must be 100 for SQL_API_ALL_FUNCTIONS")
            elif (
                function_id == SQLApi.SQL_API_ODBC3_ALL_FUNCTIONS
                and len(supported_ptr.cdata) != SQL_API_ODBC3_ALL_FUNCTIONS_SIZE
            ):
                raise ValueError(
                    "Array length must be SQL_API_ODBC3_ALL_FUNCTIONS_SIZE for SQL_API_ODBC3_ALL_FUNCTIONS"
                )

        sql_return = SQLReturn(
            self._lib.SQLGetFunctions(
                connection_handle,
                function_id,
                supported_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLGetFunctions: {sql_return.name}")

        return sql_return

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_ACCESSIBLE_PROCEDURES,
            InfoType.SQL_ACCESSIBLE_TABLES,
            InfoType.SQL_CATALOG_NAME,
            InfoType.SQL_COLUMN_ALIAS,
            InfoType.SQL_DATA_SOURCE_READ_ONLY,
            InfoType.SQL_DESCRIBE_PARAMETER,
            InfoType.SQL_EXPRESSIONS_IN_ORDERBY,
            InfoType.SQL_INTEGRITY,
            InfoType.SQL_LIKE_ESCAPE_CLAUSE,
            InfoType.SQL_MAX_ROW_SIZE_INCLUDES_LONG,
            InfoType.SQL_MULT_RESULT_SETS,
            InfoType.SQL_MULTIPLE_ACTIVE_TXN,
            InfoType.SQL_NEED_LONG_DATA_LEN,
            InfoType.SQL_ORDER_BY_COLUMNS_IN_SELECT,
            InfoType.SQL_PROCEDURES,
            InfoType.SQL_ROW_UPDATES,
        ],
        info_value_ptr: SQLWCharBooleanBuffer,
        string_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_CATALOG_NAME_SEPARATOR,
            InfoType.SQL_CATALOG_TERM,
            InfoType.SQL_COLLATION_SEQ,
            InfoType.SQL_DATA_SOURCE_NAME,
            InfoType.SQL_DATABASE_NAME,
            InfoType.SQL_DBMS_NAME,
            InfoType.SQL_DBMS_VER,
            InfoType.SQL_DM_VER,
            InfoType.SQL_DRIVER_NAME,
            InfoType.SQL_DRIVER_ODBC_VER,
            InfoType.SQL_DRIVER_VER,
            InfoType.SQL_IDENTIFIER_QUOTE_CHAR,
            InfoType.SQL_KEYWORDS,
            InfoType.SQL_ODBC_VER,
            InfoType.SQL_PROCEDURE_TERM,
            InfoType.SQL_SCHEMA_TERM,
            InfoType.SQL_SEARCH_PATTERN_ESCAPE,
            InfoType.SQL_SERVER_NAME,
            InfoType.SQL_SPECIAL_CHARACTERS,
            InfoType.SQL_TABLE_TERM,
            InfoType.SQL_USER_NAME,
            InfoType.SQL_XOPEN_CLI_YEAR,
        ],
        info_value_ptr: SQLWCharBuffer,
        string_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_ACTIVE_ENVIRONMENTS,
            InfoType.SQL_MAX_CATALOG_NAME_LEN,
            InfoType.SQL_MAX_CONCURRENT_ACTIVITIES,
            InfoType.SQL_MAX_COLUMN_NAME_LEN,
            InfoType.SQL_MAX_COLUMNS_IN_GROUP_BY,
            InfoType.SQL_MAX_COLUMNS_IN_INDEX,
            InfoType.SQL_MAX_COLUMNS_IN_ORDER_BY,
            InfoType.SQL_MAX_COLUMNS_IN_SELECT,
            InfoType.SQL_MAX_COLUMNS_IN_TABLE,
            InfoType.SQL_MAX_CURSOR_NAME_LEN,
            InfoType.SQL_MAX_DRIVER_CONNECTIONS,
            InfoType.SQL_MAX_IDENTIFIER_LEN,
            InfoType.SQL_MAX_PROCEDURE_NAME_LEN,
            InfoType.SQL_MAX_SCHEMA_NAME_LEN,
            InfoType.SQL_MAX_TABLE_NAME_LEN,
            InfoType.SQL_MAX_TABLES_IN_SELECT,
            InfoType.SQL_MAX_USER_NAME_LEN,
        ],
        info_value_ptr: SQLUSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_MAX_ASYNC_CONCURRENT_STATEMENTS,
            InfoType.SQL_MAX_BINARY_LITERAL_LEN,
            InfoType.SQL_MAX_CHAR_LITERAL_LEN,
            InfoType.SQL_MAX_INDEX_SIZE,
            InfoType.SQL_MAX_ROW_SIZE,
            InfoType.SQL_MAX_STATEMENT_LEN,
        ],
        info_value_ptr: SQLUIntegerPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_AGGREGATE_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLAggregateFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ALTER_DOMAIN],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLAlterDomain],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ALTER_TABLE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLAlterTable],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ASYNC_DBC_FUNCTIONS],
        info_value_ptr: SQLUIntegerEnumPointer[SQLAsyncDbcFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ASYNC_MODE],
        info_value_ptr: SQLUIntegerEnumPointer[SQLAsyncMode],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ASYNC_NOTIFICATION],
        info_value_ptr: SQLUIntegerEnumPointer[SQLAsyncNotification],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_BATCH_ROW_COUNT],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLBatchRowCount],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_BATCH_SUPPORT],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLBatchSupport],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_BOOKMARK_PERSISTENCE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLBookmarkPersistence],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CATALOG_LOCATION],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLCatalogLocation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CATALOG_USAGE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCatalogUsage],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CONCAT_NULL_BEHAVIOR],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLConcatNullBehavior],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_CONVERT_BIGINT,
            InfoType.SQL_CONVERT_BINARY,
            InfoType.SQL_CONVERT_BIT,
            InfoType.SQL_CONVERT_CHAR,
            InfoType.SQL_CONVERT_GUID,
            InfoType.SQL_CONVERT_DATE,
            InfoType.SQL_CONVERT_DECIMAL,
            InfoType.SQL_CONVERT_DOUBLE,
            InfoType.SQL_CONVERT_FLOAT,
            InfoType.SQL_CONVERT_INTEGER,
            InfoType.SQL_CONVERT_INTERVAL_YEAR_MONTH,
            InfoType.SQL_CONVERT_INTERVAL_DAY_TIME,
            InfoType.SQL_CONVERT_LONGVARBINARY,
            InfoType.SQL_CONVERT_LONGVARCHAR,
            InfoType.SQL_CONVERT_NUMERIC,
            InfoType.SQL_CONVERT_REAL,
            InfoType.SQL_CONVERT_SMALLINT,
            InfoType.SQL_CONVERT_TIME,
            InfoType.SQL_CONVERT_TIMESTAMP,
            InfoType.SQL_CONVERT_TINYINT,
            InfoType.SQL_CONVERT_VARBINARY,
            InfoType.SQL_CONVERT_VARCHAR,
            InfoType.SQL_CONVERT_WCHAR,
            InfoType.SQL_CONVERT_WLONGVARCHAR,
            InfoType.SQL_CONVERT_WVARCHAR,
        ],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLConvert],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CONVERT_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLConvertFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CORRELATION_NAME],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLCorrelationName],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_ASSERTION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateAssertion],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_CHARACTER_SET],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateCharacterSet],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_COLLATION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateCollation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_DOMAIN],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateDomain],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_SCHEMA],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateSchema],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_TABLE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateTable],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_TRANSLATION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateTranslation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CREATE_VIEW],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCreateView],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_DYNAMIC_CURSOR_ATTRIBUTES1,
            InfoType.SQL_FORWARD_ONLY_CURSOR_ATTRIBUTES1,
            InfoType.SQL_KEYSET_CURSOR_ATTRIBUTES1,
            InfoType.SQL_STATIC_CURSOR_ATTRIBUTES1,
        ],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCursorAttributes1],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[
            InfoType.SQL_DYNAMIC_CURSOR_ATTRIBUTES2,
            InfoType.SQL_FORWARD_ONLY_CURSOR_ATTRIBUTES2,
            InfoType.SQL_KEYSET_CURSOR_ATTRIBUTES2,
            InfoType.SQL_STATIC_CURSOR_ATTRIBUTES2,
        ],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLCursorAttributes2],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CURSOR_COMMIT_BEHAVIOR],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLCursorCommitBehavior],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CURSOR_ROLLBACK_BEHAVIOR],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLCursorRollbackBehavior],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_CURSOR_SENSITIVITY],
        info_value_ptr: SQLUIntegerEnumPointer[SQLCursorSensitivity],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DATETIME_LITERALS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDatetimeLiterals],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DDL_INDEX],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDdlIndex],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DEFAULT_TXN_ISOLATION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLTxnIsolationOption],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DRIVER_AWARE_POOLING_SUPPORTED],
        info_value_ptr: SQLUIntegerEnumPointer[SQLDriverAwarePoolingSupported],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_ASSERTION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropAssertion],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_CHARACTER_SET],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropCharacterSet],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_COLLATION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropCollation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_DOMAIN],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropDomain],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_SCHEMA],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropSchema],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_TABLE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropTable],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_TRANSLATION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropTranslation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_DROP_VIEW],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLDropView],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_FILE_USAGE],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLFileUsage],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_GETDATA_EXTENSIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLGetDataExtensions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_GROUP_BY],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLGroupBy],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_IDENTIFIER_CASE],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLIdentifierCase],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_INDEX_KEYWORDS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLIndexKeywords],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_INFO_SCHEMA_VIEWS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLInfoSchemaViews],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_INSERT_STATEMENT],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLInsertStatement],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_NON_NULLABLE_COLUMNS],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLNonNullableColumns],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_NULL_COLLATION],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLNullCollation],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_NUMERIC_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLNumericFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ODBC_INTERFACE_CONFORMANCE],
        info_value_ptr: SQLUIntegerEnumPointer[SQLOdbcInterfaceConformance],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ODBC_SAG_CLI_CONFORMANCE],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLOdbcSagCliConformance],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_ODBC_SQL_CONFORMANCE],
        info_value_ptr: SQLSmallIntEnumPointer[SQLOdbcSqlConformance],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_OJ_CAPABILITIES],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLOuterJoinCapabilities],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_OUTER_JOINS],
        info_value_ptr: SQLWCharStrEnumBuffer[SQLOuterJoins],
        string_length_ptr: SQLSmallIntPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_PARAM_ARRAY_ROW_COUNTS],
        info_value_ptr: SQLUIntegerEnumPointer[SQLParamArrayRowCounts],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_PARAM_ARRAY_SELECTS],
        info_value_ptr: SQLUIntegerEnumPointer[SQLParamArraySelects],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_QUOTED_IDENTIFIER_CASE],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLIdentifierCase],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SCHEMA_USAGE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSchemaUsage],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SCROLL_CONCURRENCY],
        info_value_ptr: SQLIntegerBitmaskPointer[SQLScrollConcurrency],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SCROLL_OPTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLScrollOptions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL_CONFORMANCE],
        info_value_ptr: SQLUIntegerEnumPointer[SQLSqlConformance],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_DATETIME_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92DatetimeFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_FOREIGN_KEY_DELETE_RULE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92ForeignKeyDeleteRule],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_FOREIGN_KEY_UPDATE_RULE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92ForeignKeyUpdateRule],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_GRANT],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92Grant],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_NUMERIC_VALUE_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92NumericValueFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_PREDICATES],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92Predicates],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_RELATIONAL_JOIN_OPERATORS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92RelationalJoinOperators],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_REVOKE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92Revoke],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_ROW_VALUE_CONSTRUCTOR],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92RowValueConstructor],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_STRING_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92StringFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SQL92_VALUE_EXPRESSIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSql92ValueExpressions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_STANDARD_CLI_CONFORMANCE],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLStandardCliConformance],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_STRING_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLStringFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SUBQUERIES],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSubqueries],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_SYSTEM_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLSystemFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_TIMEDATE_ADD_INTERVALS, InfoType.SQL_TIMEDATE_DIFF_INTERVALS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLTimestampIntervals],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_TIMEDATE_FUNCTIONS],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLTimeDateFunctions],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_TXN_CAPABLE],
        info_value_ptr: SQLUSmallIntEnumPointer[SQLTxnCapable],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_TXN_ISOLATION_OPTION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLTxnIsolationOption],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    @overload
    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: Literal[InfoType.SQL_UNION],
        info_value_ptr: SQLUIntegerBitmaskPointer[SQLUnion],
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]: ...

    def sql_get_info_w(
        self,
        connection_handle: HDBC,
        info_type: InfoType,
        info_value_ptr: Pointer[Any] | SQLWCharBuffer,
        string_length_ptr: SQLSmallIntPointer | None = None,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Return information about the driver and data source associated with a connection.

        :param connection_handle: Connection handle.
        :param info_type: Type of information.
        :param info_value_ptr: Pointer to a buffer in which to return the information. Depending on the InfoType
            requested, the information will be one of the following: a null-terminated character string, an SQLUSMALLINT
            value, an SQLUINTEGER bitmask, an SQLUINTEGER flag, a SQLUINTEGER binary value, or a SQLULEN value.
        :param string_length_ptr: Pointer to a buffer in which to return the total number of bytes (excluding the null-
            termination character for character data) available to return in info_value_ptr. For character data, if the
            number of bytes available to return is greater than or equal to the length of the buffer, the information is
            truncated to the length of the buffer minus the length of a null-termination character and is null-
            terminated by the driver.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLGetInfoW(
                connection_handle,
                info_type,
                info_value_ptr.cdata,
                FFI.sizeof(info_value_ptr.cdata),
                FFI.NULL if string_length_ptr is None else string_length_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLGetInfoW: {sql_return.name}")

        return sql_return

    def sql_get_type_info_w(
        self, statement_handle: HSTMT, data_type: SQLDataType
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Return information about data types supported by the data source in the form of a SQL result set.

        The data types are intended for use in Data Definition Language (DDL) statements.

        :param statement_handle: Statement handle for the result set.
        :param data_type: The SQL data type. May be a driver-specific data type. SQL_ALL_TYPES specifies that
            information about all data types should be returned.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLGetTypeInfoW(
                statement_handle,
                data_type,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLNativeSql: {sql_return.name}")

        return sql_return

    def sql_native_sql_w(
        self,
        connection_handle: HDBC,
        statement_text: str,
        out_statement_text: SQLWCharBuffer,
        out_statement_length_ptr: SQLIntegerPointer,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Return the SQL string as modified by the driver. SQLNativeSql does not execute the SQL statement.

        :param connection_handle: Connection handle.
        :param statement_text: SQL text string to be translated.
        :param out_statement_text: Pointer to a buffer in which to return the translated SQL string.
        :param out_statement_length_ptr: Pointer to a buffer in which to return the total number of characters
            (excluding null-termination) available to return in *OutStatementText. If the number of characters available
            to return is greater than or equal to BufferLength, the translated SQL string in *OutStatementText is
            truncated to BufferLength minus the length of a null-termination character.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        # In theory, SQLNativeSQL is supposed to translate the ODBC escape clauses in the text provided and return the
        # translated SQL string. Microsoft's ODBC docs give several examples of what output to expect for various escape
        # clauses and drivers:
        #
        # https://learn.microsoft.com/en-us/sql/odbc/reference/syntax/sqlnativesql-function#comments
        #
        # In practice, barely any drivers implement this and, if they do, it is only partially implemented at best.
        #
        # MySQL and PostgreSQL drivers just return a copy of the input string.
        #
        # https://github.com/mysql/mysql-connector-odbc/blob/460666b544126973809cd6e8d21f364c99fa7c87/driver/unicode.cc#L763
        #
        # https://github.com/postgresql-interfaces/psqlodbc/blob/95b35ac7cb2c9ea9df087fda08a695d89b8f8134/execute.c#L1414
        #
        # FreeTDS seems to do some level of translation, but only for Sybase? It also has a table mapping ODBC escapes
        # to actual functions, but it is behind a line that reads `#if 0 /* developing ... */`.
        #
        # https://github.com/FreeTDS/freetds/blob/master/src/odbc/native.c
        #
        # Even Microsoft's Native Client docs state that it "satisfies SQLNativeSql requests without visiting the
        # server", merely checking the syntax of the input SQL. It provides no guarantees about whether it will be
        # handled correctly at execution time.
        #
        # https://learn.microsoft.com/en-us/sql/relational-databases/native-client-odbc-api/sqlnativesql

        in_statement = encode_sqlwchar_buffer(statement_text)

        sql_return = SQLReturn(
            self._lib.SQLNativeSqlW(
                connection_handle,
                in_statement,
                len(statement_text),
                out_statement_text.cdata,
                len(out_statement_text.cdata),
                out_statement_length_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLNativeSql: {sql_return.name}")

        return sql_return

    def sql_num_result_cols(
        self, statement_handle: HSTMT, column_count_ptr: SQLSmallIntPointer
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_STILL_EXECUTING,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Return the number of columns in a result set.

        Can be called successfully only when the statement is in the prepared, executed, or positioned state.

        If the statement associated with the statement handle does not return columns, the return value from this method
        will be 0.

        :param statement_handle: Statement handle.
        :param column_count_ptr: Pointer to a buffer in which to return the number of columns in the result set. This
            count does not include a bound bookmark column.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(self._lib.SQLNumResultCols(statement_handle, column_count_ptr.cdata))

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_STILL_EXECUTING,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLNumResultCols: {sql_return.name}")

        return sql_return

    def sql_row_count(
        self, statement_handle: HSTMT, row_count_ptr: SQLLenPointer
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE
    ]:
        """Return the number of rows affected by a statement.

        This can be:
        - The number of rows affected by an INSERT, UPDATE or DELETE statement.
        - An SQL_ADD, SQL_UPDATE_BY_BOOKMARK, or SQL_DELETE_BY_BOOKMARK operation in SQLBulkOperations.
        - An SQL_UPDATE or SQL_DELETE operation in SQLSetPos.

        Some data sources may be able to return the number of rows returned by a SELECT statement.

        :param statement_handle: Statement handle.
        :param row_count_ptr: Points to a buffer in which to return a row count.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLRowCount(
                statement_handle,
                row_count_ptr.cdata,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLRowCount: {sql_return.name}")

        return sql_return

    @overload
    def sql_set_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_ACCESS_MODE],
        value: SQLAttrAccessMode,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]: ...

    @overload
    def sql_set_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_AUTOCOMMIT],
        value: SQLAttrAutocommit,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]: ...

    @overload
    def sql_set_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: Literal[ConnectionAttribute.SQL_ATTR_TRACE],
        value: SQLAttrTrace,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]: ...

    def sql_set_connect_attr_w(
        self,
        connection_handle: HDBC,
        attribute: ConnectionAttribute,
        value: IntEnum | str,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
        SQLReturn.SQL_STILL_EXECUTING,
    ]:
        """Set an attribute on a connection.

        This method calls SQLSetConnectAttrW in the driver manager, which sets attributes that govern aspects of
        connections.

        :param connection_handle: The Connection.
        :param attribute: The attribute to set.
        :param value: The value to set. Depending on the value of `attribute`, `value` will either be a 32-bit integer
            or a string.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLSetConnectAttrW(
                connection_handle,
                attribute,
                FFI.cast("SQLPOINTER", value),
                SQL_NTS,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
            SQLReturn.SQL_STILL_EXECUTING,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLSetConnectAttrW: {sql_return.name}")

        return sql_return

    @overload
    def sql_set_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_ODBC_VERSION],
        value: SQLAttrODBCVersion,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE
    ]: ...

    @overload
    def sql_set_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_CONNECTION_POOLING],
        value: SQLAttrConnectionPooling,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE
    ]: ...

    @overload
    def sql_set_env_attr(
        self,
        environment_handle: HENV,
        attribute: Literal[EnvironmentAttribute.SQL_ATTR_CP_MATCH],
        value: SQLAttrCPMatch,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE
    ]: ...

    def sql_set_env_attr(
        self,
        environment_handle: HENV,
        attribute: EnvironmentAttribute,
        value: IntEnum | str,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO, SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE
    ]:
        """Set an attribute on an environment.

        :param environment_handle: The ODBC environment handle (HENV).
        :param attribute: The attribute to set.
        :param value: The value to set. Depending on the value of `attribute`, `value` will either be a 32-bit integer
            or a string.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLSetEnvAttr(
                environment_handle,
                attribute,
                FFI.cast("SQLPOINTER", value),
                SQL_NTS,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLSetEnvAttr: {sql_return.name}")

        return sql_return

    def sql_tables_w(
        self,
        statement_handle: HSTMT,
        catalog_name: str | None = None,
        schema_name: str | None = None,
        table_name: str | None = None,
        table_type: str | None = None,
    ) -> Literal[
        SQLReturn.SQL_SUCCESS,
        SQLReturn.SQL_SUCCESS_WITH_INFO,
        SQLReturn.SQL_STILL_EXECUTING,
        SQLReturn.SQL_ERROR,
        SQLReturn.SQL_INVALID_HANDLE,
    ]:
        """Generate a list of table, catalog, or schema names, and table types as a result set.

        SQLTables lists all tables in the requested range. A user may or may not have SELECT privileges to any of these
        tables. To check accessibility, an application can:

        - Call SQLGetInfo and check the SQL_ACCESSIBLE_TABLES information type.
        - Call SQLTablePrivileges to check the privileges for each table.

        Otherwise, the application must be able to handle a situation where the user selects a table for which SELECT
        privileges are not granted.

        The SchemaName and TableName arguments accept search patterns. The CatalogName argument accepts search patterns
        if the SQL_ODBC_VERSION environment attribute is SQL_OV_ODBC3; it does not accept search patterns if
        SQL_OV_ODBC2 is set. If SQL_OV_ODBC3 is set, an ODBC 3*.x* driver will require that wildcard characters in the
        CatalogName argument be escaped to be treated literally.

        To support enumeration of catalogs, schemas, and table types, the following special semantics are defined for
        the CatalogName, SchemaName, TableName, and TableType arguments of SQLTables:

        - If CatalogName is SQL_ALL_CATALOGS and SchemaName and TableName are empty strings, the result set contains a
          list of valid catalogs for the data source. (All columns except the TABLE_CAT column contain NULLs.)
        - If SchemaName is SQL_ALL_SCHEMAS and CatalogName and TableName are empty strings, the result set contains a
          list of valid schemas for the data source. (All columns except the TABLE_SCHEM column contain NULLs.)
        - If TableType is SQL_ALL_TABLE_TYPES and CatalogName, SchemaName, and TableName are empty strings, the result
          set contains a list of valid table types for the data source. (All columns except the TABLE_TYPE column
          contain NULLs.)

        If TableType is not an empty string, it must contain a list of comma-separated values for the types of interest;
        each value can be enclosed in single quotation marks (') or unquoted, for example, 'TABLE', 'VIEW' or TABLE,
        VIEW. An application should always specify the table type in uppercase; the driver should convert the table type
        to whatever case is needed by the data source. If the data source does not support a specified table type,
        SQLTables does not return any results for that type.

        SQLTables returns the results as a standard result set, ordered by TABLE_TYPE, TABLE_CAT, TABLE_SCHEM, and
        TABLE_NAME.

        To determine the actual lengths of the TABLE_CAT, TABLE_SCHEM, and TABLE_NAME columns, an application can call
        SQLGetInfo with the SQL_MAX_CATALOG_NAME_LEN, SQL_MAX_SCHEMA_NAME_LEN, and SQL_MAX_TABLE_NAME_LEN information
        types.

        Additional columns beyond column 5 (REMARKS) can be defined by the driver. An application should gain access to
        driver-specific columns by counting down from the end of the result set instead of specifying an explicit
        ordinal position.

        :param statement_handle: Statement handle for retrieved results.
        :param catalog_name: The CatalogName argument accepts search patterns if the SQL_ODBC_VERSION environment
            attribute is SQL_OV_ODBC3; it does not accept search patterns if SQL_OV_ODBC2 is set. If a driver supports
            catalogs for some tables but not for others, such as when a driver retrieves data from different DBMSs, an
            empty string ("") indicates those tables that do not have catalogs.
        :param schema_name: String search pattern for schema names. If a driver supports schemas for some tables but not
            for others, such as when the driver retrieves data from different DBMSs, an empty string ("") indicates
            those tables that do not have schemas.
        :param table_name: String search pattern for table names.
        :param table_type: A comma-separated string of table types to match.
        :return: A SQLReturn value indicating the status of the call.
        :raise RuntimeError: The SQLReturn was not one of the expected values.
        """
        sql_return = SQLReturn(
            self._lib.SQLTablesW(
                statement_handle,
                FFI.NULL if catalog_name is None else encode_sqlwchar_buffer(catalog_name),
                SQL_NTS,
                FFI.NULL if schema_name is None else encode_sqlwchar_buffer(schema_name),
                SQL_NTS,
                FFI.NULL if table_name is None else encode_sqlwchar_buffer(table_name),
                SQL_NTS,
                FFI.NULL if table_type is None else encode_sqlwchar_buffer(table_type),
                SQL_NTS,
            )
        )

        if sql_return not in {
            SQLReturn.SQL_SUCCESS,
            SQLReturn.SQL_SUCCESS_WITH_INFO,
            SQLReturn.SQL_STILL_EXECUTING,
            SQLReturn.SQL_ERROR,
            SQLReturn.SQL_INVALID_HANDLE,
        }:
            raise RuntimeError(f"Unexpected SQLReturn for SQLTablesW: {sql_return.name}")

        return sql_return
