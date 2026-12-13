"""Provides a Python abstraction over an ODBC statement handle (HSTMT)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final, Self

from odbcffi.odbc.enums import HandleType, SQLReturn
from odbcffi.odbc.ffi import HSTMTPointer
from odbcffi.odbc.helpers.diagnostics import raise_odbc_error_from_diagnostics

if TYPE_CHECKING:
    from types import TracebackType

    from odbcffi.odbc.connection import Connection
    from odbcffi.odbc.driver_manager import DriverManager
    from odbcffi.odbc.types import HSTMT

__all__ = ["Statement"]


class Statement:
    """Python abstraction over an ODBC statement handle (HSTMT)."""

    def __init__(self, connection: Connection) -> None:
        """Initialize the Statement instance.

        :param connection: The parent Connection instance.
        """
        self.connection: Final = connection
        self._hstmt: HSTMT | None = None

    def __enter__(self) -> Self:
        """Allocate resources before entering the context."""
        if self._hstmt is not None:
            raise RuntimeError("Cannot enter context manager twice")

        output_handle_ptr = HSTMTPointer()

        sql_return = self.driver_manager.sql_alloc_handle(
            handle_type=HandleType.SQL_HANDLE_STMT,
            input_handle=self.connection.hdbc,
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
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.connection.hdbc,
                    handle_type=HandleType.SQL_HANDLE_DBC,
                )

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Ensure resources are cleaned up on exit."""
        if self._hstmt is None:
            return

        sql_return = self.driver_manager.sql_free_handle(handle_type=HandleType.SQL_HANDLE_STMT, handle=self._hstmt)

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                self._henv = None
                return
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.hstmt,
                    handle_type=HandleType.SQL_HANDLE_STMT,
                )

    @property
    def driver_manager(self) -> DriverManager:
        """The ``DriverManager`` via which this Statement's handle (HSTMT) was allocated.

        :return: The ``DriverManager`` instance.
        """
        return self.connection.driver_manager

    @property
    def hstmt(self) -> HSTMT:
        """The raw statement handle (HSTMT).

        :return: The raw statement handle (HSTMT)
        :raise AttributeError: The statement handle (HSTMT) has not been allocated yet.
        """
        if (hstmt := self._hstmt) is None:
            raise AttributeError("The statement handle (HSTMT) has not been allocated yet.")
        return hstmt
