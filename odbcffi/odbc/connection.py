"""Provides a Python abstraction over an ODBC connection handle (HDBC)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final

from .enums import (
    ConnectionAttribute,
    HandleType,
    InfoType,
    SQLAttrAccessMode,
    SQLAttrAutocommit,
    SQLReturn,
)
from .ffi import HDBCPointer, SQLUIntegerEnumPointer, SQLUSmallIntPointer
from .helpers.diagnostics import raise_odbc_error_from_diagnostics

if TYPE_CHECKING:
    from types import TracebackType
    from typing import Self

    from .driver_manager import DriverManager
    from .environment import Environment
    from .types import HDBC

__all__ = ["Connection"]


class Connection:
    """Python abstraction over an ODBC connection handle (HDBC)."""

    def __init__(self, environment: Environment) -> None:
        """Initialise the Connection instance, bound to the given ``Environment`` instance.

        The underlying HDBC handle is not allocated until the connection is entered as a context manager. Likewise, no
        connection to the data source is established until ``open`` is called.

        :param environment: The parent Environment instance.
        """
        self.environment: Final = environment
        """The Environment that this Connection instance belongs to."""
        self._hdbc: HDBC | None = None
        self.__open = False

    def __enter__(self) -> Self:
        """Allocate resources before entering the context."""
        if self._hdbc is not None:
            raise RuntimeError("Cannot enter context manager twice")

        output_handle_ptr = HDBCPointer()

        sql_return = self.environment.driver_manager.sql_alloc_handle(
            handle_type=HandleType.SQL_HANDLE_DBC,
            input_handle=self.environment.henv,
            output_handle_ptr=output_handle_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                self._hdbc = output_handle_ptr.dereference()
                return self
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.environment.driver_manager,
                    sql_return=sql_return,
                    handle=self.environment.henv,
                    handle_type=HandleType.SQL_HANDLE_ENV,
                )

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Close the connection and free the underlying handle on context exit.

        If the connection is currently open, ``close`` is called before delegating to the base ``Handle`` implementation
        to release the HDBC handle.

        Any exception raised within the context is propagated unchanged.
        """
        self.close()

        sql_return = self.driver_manager.sql_free_handle(handle_type=HandleType.SQL_HANDLE_DBC, handle=self.hdbc)

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                self._hdbc = None
                return
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    def open(self, connection_string: str) -> Self:
        """Establish a connection using the given connection string.

        This method invokes ``SQLDriverConnectW`` on the underlying HDBC handle. It must be called after entering the
        context manager (i.e. after the handle has been allocated), and may only be called once per instance.

        :param connection_string: The ODBC connection string.
        :return: This ``Connection`` instance.
        :raise RuntimeError: If called outside a ``with`` block or if the connection is already open.
        """
        if self.__open:
            raise RuntimeError("Cannot open connection twice")
        self.driver_manager.sql_driver_connect_w(
            self.hdbc,
            connection_string,
        )
        self.__open = True
        return self

    def close(self) -> None:
        """Disconnect the current connection if it is open.

        This calls ``SQLDisconnect`` on the underlying HDBC handle. If the connection is not open or the handle has not
        been allocated, this method does nothing.

        It is safe to call this method multiple times.
        """
        if not self.__open:
            return
        if self._hdbc is None:
            return
        self.driver_manager.sql_disconnect(self.hdbc)
        self.__open = False

    @property
    def access_mode(self) -> SQLAttrAccessMode:
        """A ``SQLAttrAccessMode`` instance representing the access mode of the underlying connection.

        Can be set either before or after the connection is open, depending on the driver. Interoperable applications do
        so before connecting as some drivers do not support doing so after.
        """
        value_ptr = SQLUIntegerEnumPointer(SQLAttrAccessMode)

        sql_return = self.driver_manager.sql_get_connect_attr_w(
            connection_handle=self.hdbc,
            attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
            value_ptr=value_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return value_ptr.dereference()
            case SQLReturn.SQL_SUCCESS_WITH_INFO | SQLReturn.SQL_NO_DATA:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    @access_mode.setter
    def access_mode(self, value: SQLAttrAccessMode) -> None:
        sql_return = self.driver_manager.sql_set_connect_attr_w(
            connection_handle=self.hdbc,
            attribute=ConnectionAttribute.SQL_ATTR_ACCESS_MODE,
            value=value,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_STILL_EXECUTING:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    @property
    def autocommit(self) -> SQLAttrAutocommit:
        """A ``SQLAttrAutocommit`` indicating whether autocommit is enabled or disabled.

        When set to False, applications should call SQLEndTran(SQL_ROLLBACK) if any API returns SQL_ERROR to ensure
        transactional consistency.
        """
        value_ptr = SQLUIntegerEnumPointer(SQLAttrAutocommit)

        sql_return = self.driver_manager.sql_get_connect_attr_w(
            connection_handle=self.hdbc,
            attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
            value_ptr=value_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return value_ptr.dereference()
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_NO_DATA:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    @autocommit.setter
    def autocommit(self, value: SQLAttrAutocommit) -> None:
        sql_return = self.driver_manager.sql_set_connect_attr_w(
            connection_handle=self.hdbc,
            attribute=ConnectionAttribute.SQL_ATTR_AUTOCOMMIT,
            value=value,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_STILL_EXECUTING:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    @property
    def driver_manager(self) -> DriverManager:
        """The ``DriverManager`` via which this Connection's handle (HDBC) was allocated.

        :return: The ``DriverManager`` instance.
        """
        return self.environment.driver_manager

    @property
    def hdbc(self) -> HDBC:
        """The raw connection handle (HDBC).

        :return: The raw connection handle (HDBC)
        :raise AttributeError: The connection handle (HDBC) has not been allocated yet.
        """
        if (hdbc := self._hdbc) is None:
            raise AttributeError("The environment handle (HENV) has not been allocated yet.")
        return hdbc

    @property
    def max_concurrent_activities(self) -> int:
        """The maximum number of concurrent activities that the driver can support for a connection.

        This value can reflect a limitation imposed by either the driver or the data source. If there is no specified
        limit or the limit is unknown, this value is set to ``0``.

        The Connection must have an open connection before this property is accessed.

        :raise ODBCError: The connection is not open yet.
        """
        info_value_ptr = SQLUSmallIntPointer()

        sql_return = self.driver_manager.sql_get_info_w(
            connection_handle=self.hdbc,
            info_type=InfoType.SQL_MAX_CONCURRENT_ACTIVITIES,
            info_value_ptr=info_value_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return info_value_ptr.dereference()
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )
