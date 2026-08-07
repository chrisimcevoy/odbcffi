"""Provides a Python abstraction over an ODBC statement handle (HSTMT)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from odbcffi.odbc.base import Handle
from odbcffi.odbc.enums import HandleType

if TYPE_CHECKING:
    from odbcffi.odbc.connection import Connection

__all__ = ["Statement"]


class Statement(Handle):
    """Python abstraction over an ODBC statement handle (HSTMT)."""

    def __init__(self, connection: Connection) -> None:
        """Initialize the StatementHandle instance.

        :param connection: The parent ConnectionHandle instance.
        """
        super().__init__(
            handle_type=HandleType.SQL_HANDLE_STMT,
            driver_manager=connection._driver_manager,
        )
        self._parent = connection
