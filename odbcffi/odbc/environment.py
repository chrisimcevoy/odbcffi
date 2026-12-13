"""Provides a Python abstraction over an ODBC environment handle (HENV)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final

from odbcffi.odbc.enums import (
    EnvironmentAttribute,
    HandleType,
    SQLAttrODBCVersion,
    SQLReturn,
)

from .ffi import HENVPointer, SQLUIntegerEnumPointer
from .helpers.diagnostics import raise_odbc_error_from_diagnostics

if TYPE_CHECKING:
    from types import TracebackType
    from typing import Self

    from .driver_manager import DriverManager
    from .types import HENV

__all__ = ["Environment"]


class Environment:
    """Python abstraction over an ODBC environment handle (HENV)."""

    def __init__(self, driver_manager: DriverManager) -> None:
        """Initialise the Environment instance.

        :param driver_manager: The DriverManager instance via which this Environment will be allocated.
        """
        self.driver_manager: Final = driver_manager
        """The ``DriverManager`` via which the Environment is allocated."""
        self._henv: HENV | None = None

    def __enter__(self) -> Self:
        """Allocate resources before entering the context."""
        if self._henv is not None:
            raise RuntimeError("Cannot enter context manager twice")

        output_handle_ptr = HENVPointer()

        sql_return = self.driver_manager.sql_alloc_handle(
            handle_type=HandleType.SQL_HANDLE_ENV,
            input_handle=None,
            output_handle_ptr=output_handle_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                self._henv = output_handle_ptr.dereference()
                self.odbc_version = SQLAttrODBCVersion.SQL_OV_ODBC3_80
                return self
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.henv,
                    handle_type=HandleType.SQL_HANDLE_ENV,
                )

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Ensure resources are cleaned up on exit."""
        if self._henv is None:
            return

        sql_return = self.driver_manager.sql_free_handle(handle_type=HandleType.SQL_HANDLE_ENV, handle=self._henv)

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                self._henv = None
                return
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.henv,
                    handle_type=HandleType.SQL_HANDLE_ENV,
                )

    @property
    def henv(self) -> HENV:
        """The raw environment handle (HENV).

        :return: The raw environment handle (HENV).
        :raise AttributeError: The environment handle (HENV) has not been allocated yet.
        """
        if (henv := self._henv) is None:
            raise AttributeError("The environment handle (HENV) has not been allocated yet.")
        return henv

    @property
    def odbc_version(self) -> SQLAttrODBCVersion:
        """The Environment's ODBC version.

        An application must set this environment attribute before it calls any function that has an SQLHENV argument, or
        the call will return SQLSTATE HY010 (Function sequence error). It is driver-specific whether additional behavior
        exists for these environmental flags.
        """
        value_ptr = SQLUIntegerEnumPointer(SQLAttrODBCVersion)

        sql_return = self.driver_manager.sql_get_env_attr(
            environment_handle=self.henv,
            attribute=EnvironmentAttribute.SQL_ATTR_ODBC_VERSION,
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
                    handle=self.henv,
                    handle_type=HandleType.SQL_HANDLE_ENV,
                )

    @odbc_version.setter
    def odbc_version(self, value: SQLAttrODBCVersion) -> None:
        sql_return = self.driver_manager.sql_set_env_attr(
            environment_handle=self.henv,
            attribute=EnvironmentAttribute.SQL_ATTR_ODBC_VERSION,
            value=value,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                return
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=self.driver_manager,
                    sql_return=sql_return,
                    handle=self.henv,
                    handle_type=HandleType.SQL_HANDLE_ENV,
                )
