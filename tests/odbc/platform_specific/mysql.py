import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.types import HSTMT
from tests.odbc.platform_specific.base import BaseSQLTablesWTest


class SQLTablesWTest(BaseSQLTablesWTest):
    @property
    def expected_result_set_for_default_arguments(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "columns_priv",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Column privileges",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "component",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Components",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "db",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Database privileges",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "default_roles",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Default roles",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "engine_cost",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "func",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "User defined functions",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "general_log",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "General log",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "global_grants",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Extended global grants",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "gtid_executed",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "help_category",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "help categories",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "help_keyword",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "help keywords",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "help_relation",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "keyword-topic relation",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "help_topic",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "help topics",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "innodb_index_stats",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "innodb_table_stats",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "ndb_binlog_index",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "password_history",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Password history for user accounts",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "plugin",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "MySQL plugins",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "procs_priv",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Procedure privileges",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "proxies_priv",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "User proxy privileges",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "replication_asynchronous_connection_failover",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "The source configuration details",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "replication_asynchronous_connection_failover_managed",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "The managed source configuration details",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "replication_group_configuration_version",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "The group configuration version.",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "replication_group_member_actions",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "The member actions configuration.",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "role_edges",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Role hierarchy and role grants",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "server_cost",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "servers",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "MySQL Foreign Servers table",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "slave_master_info",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Master Information",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "slave_relay_log_info",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Relay Log Information",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "slave_worker_info",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Worker Information",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "slow_log",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Slow log",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "tables_priv",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Table privileges",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "time_zone",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Time zones",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "time_zone_leap_second",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Leap seconds information for time zones",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "time_zone_name",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Time zone names",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "time_zone_transition",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Time zone transitions",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "time_zone_transition_type",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Time zone transition types",
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": "user",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "Users and global privileges",
            },
        ]

    @property
    def expected_result_set_for_all_catalog_names(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": "information_schema",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "mysql",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "performance_schema",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "sys",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
        ]

    @property
    def expected_result_set_for_all_schema_names(self) -> list[dict[str, str | None]]:
        return []

    @property
    def expected_result_set_for_all_table_types(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "SYSTEM TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
        ]

    @pytest.mark.xfail(reason="Broken since somewhere between versions 8.0.34 and 8.1.0 of the MySQL ODBC Connector.")
    def test_all_table_types(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:
        """
        This seems to have broken in:
            https://github.com/mysql/mysql-connector-odbc/commit/c98507c01a57e563c2afb22adde838c815bdf59d

        I tested with MySQL ODBC Connector 8.0.33 and the test passed. It failed on every version from 8.1.0 onwards. I
        didn't try the interim releases as they are only available for Windows.

        The memory allocation refactoring replaced myodbc_memdup() with charPtrBuf::set(). charPtrBuf::set()
        incorrectly uses the fill constructor of std::vector instead of the range constructor. Every element in the
        resulting vector points to the beginning of the original pointer array, rather than to the corresponding
        character string. The driver interprets the memory occupied by NULL pointers as character data. Subsequent
        changes to the driver's length calculation machinery altered the symptoms without fixing the underlying defect.
        """
        super().test_all_table_types(driver_manager, hstmt_ro)

    @pytest.mark.xfail(reason="Support for schemas is disabled by NO_SCHEMA option, but non-empty schema is specified.")
    def test_all_schema_names(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:
        super().test_all_schema_names(driver_manager, hstmt_ro)
