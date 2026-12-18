import os

import pytest


@pytest.fixture(scope="module")
def suffix() -> str | None:
    # Tell PostgreSQL to show system tables. Useful for the SQLTables test, so we have a non-empty result set.
    # https://odbc.postgresql.org/docs/configuration/
    return "ShowSystemTables=1;"


@pytest.fixture(scope="module")
def connection_string(driver: str, suffix: str | None) -> str:
    host = os.environ.get("POSTGRESQL_HOST", "127.0.0.1")

    conn_str = f"DRIVER={{{driver}}};PORT=5432;SERVER={host};UID=sa;PWD=Password123;DATABASE=postgres;"

    if suffix:
        conn_str += suffix

    return conn_str
