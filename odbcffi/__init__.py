"""A thin abstraction over ODBC driver managers built on cffi, implementing the Python DB-API 2.0 interface."""

from __future__ import annotations

import threading
from typing import Final

from . import odbc
from .db_api import (
    Connection,
    Cursor,
    DatabaseError,
    DataError,
    Error,
    IntegrityError,
    InterfaceError,
    InternalError,
    NotSupportedError,
    OperationalError,
    ProgrammingError,
    Warning,  # noqa: A004
)
from .odbc.driver_manager import DriverManager as _DriverManager
from .odbc.environment import Environment as _Environment

__all__ = [
    "Connection",
    "Cursor",
    "DataError",
    "DatabaseError",
    "Error",
    "IntegrityError",
    "InterfaceError",
    "InternalError",
    "NotSupportedError",
    "OperationalError",
    "ProgrammingError",
    "Warning",
    "apilevel",
    "db_api",
    "odbc",
]

# region DB-API 2.0

# See https://peps.python.org/pep-0249/#module-interface

apilevel: Final = "2.0"
"""String constant stating the supported DB API level."""

threadsafety: Final = 1
"""Integer constant stating the level of thread safety the interface supports."""

paramstyle: Final = "qmark"
"""String constant stating the type of parameter marker formatting expected by the interface."""

__default_environment: _Environment | None = None
__default_environment_lock = threading.Lock()


def __get_or_create_default_environment_handle() -> _Environment:
    global __default_environment
    if (env := __default_environment) is None:
        with __default_environment_lock:
            if (env := __default_environment) is None:
                env = __default_environment = _Environment(_DriverManager.autoload())
                env.__enter__()
    return env


# endregion
