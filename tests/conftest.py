from __future__ import annotations

import os
import platform
from dataclasses import dataclass
from typing import TYPE_CHECKING

import pytest

from odbcffi.odbc.connection import Connection
from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import HandleType, SQLReturn
from odbcffi.odbc.environment import Environment
from odbcffi.odbc.ffi import HSTMTPointer
from odbcffi.odbc.helpers.diagnostics import get_diagnostics
from odbcffi.odbc.helpers.handles import allocate_hdbc, allocate_henv

if TYPE_CHECKING:
    from collections.abc import Generator

    from odbcffi.odbc.types import HDBC, HENV, HSTMT


PLATFORM = platform.system()

# These are set in docker-compose.yml.
# Default to localhost otherwise (e.g. in github actions).
MYSQL_HOST = os.environ.get("MYSQL_HOST", "127.0.0.1")
POSTGRESQL_HOST = os.environ.get("POSTGRESQL_HOST", "127.0.0.1")
SQL_SERVER_HOST = os.environ.get("SQL_SERVER_HOST", "127.0.0.1")


@dataclass(frozen=True)
class ConnectionInfo:
    """Details about a connection used in the test suite."""

    dbms_name: str
    """The name of the DBMS.

    This should match the output of SQLGetInfoW called with SQL_DBMS_NAME.
    """

    driver: str
    """The ODBC driver to use."""

    host: str
    """The host to connect to."""

    port: int
    """The port to connect to."""

    username: str
    """The username to connect with."""

    password: str
    """The password to connect with."""

    suffix: str | None = None
    """An optional suffix to add to the connection string."""

    @property
    def connection_string(self) -> str:
        connection_str = (
            f"DRIVER={{{self.driver}}};PORT={self.port};SERVER={self.host};UID={self.username};PWD={self.password};"
        )
        if self.suffix is not None:
            connection_str += self.suffix
        return connection_str


@pytest.fixture(
    scope="session",
    params=[
        pytest.param(
            ConnectionInfo(
                dbms_name="Microsoft SQL Server",
                driver="ODBC Driver 17 for SQL Server",
                host=SQL_SERVER_HOST,
                port=1433,
                username="sa",
                password="Password123",  # noqa: S106
            ),
            id="msodbcsql17",
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="Microsoft SQL Server",
                driver="ODBC Driver 18 for SQL Server",
                host=SQL_SERVER_HOST,
                port=1433,
                username="sa",
                password="Password123",  # noqa: S106
                suffix="TrustServerCertificate=yes;",
            ),
            id="msodbcsql18",
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="Microsoft SQL Server",
                driver="SQL Server",
                host=SQL_SERVER_HOST,
                port=1433,
                username="sa",
                password="Password123",  # noqa: S106
            ),
            id="SQL Server (MDAC)",
            marks=[
                pytest.mark.skipif(
                    PLATFORM != "Windows",
                    reason=f"MDAC Driver not supported on {PLATFORM}.",
                ),
            ],
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="Microsoft SQL Server",
                driver="FreeTDS",
                host=SQL_SERVER_HOST,
                port=1433,
                username="sa",
                password="Password123",  # noqa: S106
            ),
            id="FreeTDS",
            marks=[
                pytest.mark.skipif(
                    PLATFORM == "Windows",
                    reason="FreeTDS driver not supported on Windows.",
                ),
            ],
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="PostgreSQL",
                driver="PostgreSQL Unicode",
                host=POSTGRESQL_HOST,
                port=5432,
                username="sa",
                password="Password123",  # noqa: S106
                suffix=(
                    # Tell PostgreSQL to show system tables. Useful for the SQLTables test, so we have a non-empty
                    # result set.
                    # https://odbc.postgresql.org/docs/configuration/
                    "ShowSystemTables=1;"
                ),
            ),
            id="PgSQL Unicode",
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="PostgreSQL",
                driver="PostgreSQL ANSI",
                host=POSTGRESQL_HOST,
                port=5432,
                username="sa",
                password="Password123",  # noqa: S106
                suffix=(
                    "DATABASE=postgres;"
                    # Tell PostgreSQL to show system tables. Useful for the SQLTables test, so we have a non-empty
                    # result set.
                    # https://odbc.postgresql.org/docs/configuration/
                    "ShowSystemTables=1;"
                ),
            ),
            id="PgSQL ANSI",
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="MySQL",
                driver="MySQL ODBC 26.10 Unicode Driver",
                host=MYSQL_HOST,
                port=3306,
                username="root",
                password="super-secret-password",  # noqa: S106
                suffix=(
                    # Ensure we're using a database.
                    "DATABASE=mysql;"
                    # Enable multi statements.
                    # https://dev.mysql.com/doc/connector-odbc/en/connector-odbc-configuration-connection-parameters.html#codbc-dsn-option-flags
                    "OPTION=67108864;"
                ),
            ),
            id="MySQL Unicode",
        ),
        pytest.param(
            ConnectionInfo(
                dbms_name="MySQL",
                driver="MySQL ODBC 26.10 ANSI Driver",
                host=MYSQL_HOST,
                port=3306,
                username="root",
                password="super-secret-password",  # noqa: S106
                suffix=(
                    # Ensure we're using a database.
                    "DATABASE=mysql;"
                    # Enable multi statements.
                    # https://dev.mysql.com/doc/connector-odbc/en/connector-odbc-configuration-connection-parameters.html#codbc-dsn-option-flags
                    "OPTION=67108864;"
                ),
            ),
            id="MySQL ANSI",
        ),
    ],
)
def connection_info(
    request: pytest.FixtureRequest,
) -> ConnectionInfo:
    info = request.param
    assert isinstance(info, ConnectionInfo)
    return info


@pytest.fixture(scope="module")
def connection_string(connection_info: ConnectionInfo) -> str:
    return connection_info.connection_string


@pytest.fixture(scope="module")
def driver_manager() -> DriverManager:
    return DriverManager.autoload()


@pytest.fixture
def henv_rw(driver_manager: DriverManager) -> Generator[HENV]:
    """An environment handle (HENV).

    This is a function-scoped fixture used in tests which need to mutate the handle state.
    """
    with allocate_henv(driver_manager) as henv:
        yield henv


@pytest.fixture
def hdbc(driver_manager: DriverManager, henv_rw: HENV) -> Generator[HDBC]:
    """A connection handle (HDBC) that is not yet connected to a data source."""
    with allocate_hdbc(driver_manager, henv_rw) as hdbc:
        yield hdbc


@pytest.fixture
def hdbc_rw(driver_manager: DriverManager, henv_rw: HENV, connection_string: str) -> Generator[HDBC]:
    """A connection handle (HDBC) that is already connected to the data source.

    This is a function-scoped fixture used in tests which need to mutate the handle state.
    """
    with allocate_hdbc(driver_manager, henv_rw) as hdbc:
        assert driver_manager.sql_driver_connect_w(
            connection_handle=hdbc,
            in_connection_str=connection_string,
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO), get_diagnostics(
            driver_manager, hdbc, HandleType.SQL_HANDLE_DBC
        )

        yield hdbc

        assert (driver_manager.sql_disconnect(hdbc)) == SQLReturn.SQL_SUCCESS


@pytest.fixture
def hstmt_rw(driver_manager: DriverManager, hdbc_rw: HDBC) -> Generator[HSTMT]:
    """A statement handle (HSTMT) bound to an open connection (HDBC).

    This is a function-scoped fixture used in tests which need to mutate the handle state.
    """

    ptr = HSTMTPointer()

    assert (
        driver_manager.sql_alloc_handle(
            handle_type=HandleType.SQL_HANDLE_STMT,
            input_handle=hdbc_rw,
            output_handle_ptr=ptr,
        )
    ) == SQLReturn.SQL_SUCCESS

    hstmt = ptr.dereference()

    yield hstmt

    assert (
        driver_manager.sql_free_handle(
            handle_type=HandleType.SQL_HANDLE_STMT,
            handle=hstmt,
        )
        == SQLReturn.SQL_SUCCESS
    )


@pytest.fixture(scope="module")
def henv_ro(driver_manager: DriverManager) -> Generator[HENV]:
    """A read-only environment handle (HENV).

    This is a module-scoped fixture used in tests which do not need to mutate the handle state.
    """
    with allocate_henv(driver_manager) as henv:
        yield henv


@pytest.fixture(scope="module")
def hdbc_ro(driver_manager: DriverManager, henv_ro: HENV, connection_string: str) -> Generator[HDBC]:
    """A connection handle (HDBC) that is already connected to the data source.

    This is a module-scoped fixture used in tests which do not need to mutate the handle state.
    """
    with allocate_hdbc(driver_manager, henv_ro) as hdbc:
        assert driver_manager.sql_driver_connect_w(
            connection_handle=hdbc,
            in_connection_str=connection_string,
        ) in (SQLReturn.SQL_SUCCESS, SQLReturn.SQL_SUCCESS_WITH_INFO), get_diagnostics(
            driver_manager, hdbc, HandleType.SQL_HANDLE_DBC
        )

        yield hdbc

        assert (driver_manager.sql_disconnect(hdbc)) == SQLReturn.SQL_SUCCESS


@pytest.fixture(scope="module")
def hstmt_ro(driver_manager: DriverManager, hdbc_ro: HDBC) -> Generator[HSTMT]:
    """A statement handle (HSTMT) bound to an open connection (HDBC).

    This is a module-scoped fixture used in tests which do not need to mutate the handle state.
    """

    ptr = HSTMTPointer()

    assert (
        driver_manager.sql_alloc_handle(
            handle_type=HandleType.SQL_HANDLE_STMT,
            input_handle=hdbc_ro,
            output_handle_ptr=ptr,
        )
    ) == SQLReturn.SQL_SUCCESS

    hstmt = ptr.dereference()

    yield hstmt

    assert (
        driver_manager.sql_free_handle(
            handle_type=HandleType.SQL_HANDLE_STMT,
            handle=hstmt,
        )
        == SQLReturn.SQL_SUCCESS
    )


@pytest.fixture(scope="module")
def environment_ro(driver_manager: DriverManager) -> Generator[Environment]:
    """An Environment fixture, with the "module" pytest scope.

    Useful for making tests which do not mutate the environment state faster.
    """

    with Environment(driver_manager=driver_manager) as henv:
        yield henv


@pytest.fixture
def environment_rw(driver_manager: DriverManager) -> Generator[Environment]:
    """An Environment fixture, with the "module" pytest scope.

    Useful for making tests which do not mutate the environment state faster.
    """

    with Environment(driver_manager=driver_manager) as henv:
        yield henv


@pytest.fixture(scope="module")
def connection_ro(environment_ro: Environment) -> Generator[Connection]:
    """A Connection, with the "module" pytest scope."""

    with Connection(environment=environment_ro) as connection:
        yield connection


@pytest.fixture(scope="module")
def connection_ro_open(environment_ro: Environment, connection_string: str) -> Generator[Connection]:
    """A Connection, with the "module" pytest scope."""

    with Connection(environment=environment_ro) as connection:
        connection.open(connection_string)
        yield connection
        connection.close()


@pytest.fixture
def connection_rw(environment_rw: Environment) -> Generator[Connection]:
    """A Connection, with the "function" pytest scope."""

    with Connection(environment=environment_rw) as connection:
        yield connection


@pytest.fixture
def connection_rw_open(environment_rw: Environment, connection_string: str) -> Generator[Connection]:
    """A Connection, with the "function" pytest scope which is connected to the data source."""

    with Connection(environment=environment_rw) as connection:
        connection.open(connection_string)
        yield connection
        connection.close()
