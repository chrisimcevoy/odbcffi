from typing import Literal

from odbcffi.odbc.enums import *
from tests.odbc.platform_specific.base import BaseSQLGetInfoWTest, BaseSQLTablesWTest


class SQLGetInfoWTest(BaseSQLGetInfoWTest):
    @property
    def expected_sql_accessible_procedures(self) -> Literal["Y", "N"]:
        return "Y"

    @property
    def expected_sql_accessible_tables(self) -> Literal["Y", "N"]:
        return "Y"

    @property
    def expected_sql_active_environments(self) -> int:
        return 0

    @property
    def expected_sql_aggregate_functions(self) -> SQLAggregateFunctions:
        return SQLAggregateFunctions.SQL_AF_ALL

    @property
    def expected_sql_alter_domain(self) -> SQLAlterDomain:
        return SQLAlterDomain(0)

    @property
    def expected_sql_alter_table(self) -> SQLAlterTable:
        return (
            SQLAlterTable.SQL_AT_ADD_COLUMN
            | SQLAlterTable.SQL_AT_ADD_CONSTRAINT
            | SQLAlterTable.SQL_AT_ADD_COLUMN_SINGLE
            | SQLAlterTable.SQL_AT_ADD_COLUMN_DEFAULT
            | SQLAlterTable.SQL_AT_DROP_COLUMN_RESTRICT
            | SQLAlterTable.SQL_AT_ADD_TABLE_CONSTRAINT
            | SQLAlterTable.SQL_AT_CONSTRAINT_NAME_DEFINITION
        )

    @property
    def expected_sql_async_dbc_functions(self) -> SQLAsyncDbcFunctions:
        return SQLAsyncDbcFunctions.SQL_ASYNC_DBC_CAPABLE

    @property
    def expected_sql_async_mode(self) -> SQLAsyncMode:
        return SQLAsyncMode.SQL_AM_STATEMENT

    @property
    def expected_sql_batch_row_count(self) -> SQLBatchRowCount:
        return SQLBatchRowCount.SQL_BRC_EXPLICIT

    @property
    def expected_sql_batch_support(self) -> SQLBatchSupport:
        return (
            SQLBatchSupport.SQL_BS_SELECT_EXPLICIT
            | SQLBatchSupport.SQL_BS_ROW_COUNT_EXPLICIT
            | SQLBatchSupport.SQL_BS_SELECT_PROC
            | SQLBatchSupport.SQL_BS_ROW_COUNT_PROC
        )

    @property
    def expected_sql_bookmark_persistence(self) -> SQLBookmarkPersistence:
        return (
            SQLBookmarkPersistence.SQL_BP_DELETE
            | SQLBookmarkPersistence.SQL_BP_UPDATE
            | SQLBookmarkPersistence.SQL_BP_SCROLL
        )

    @property
    def expected_sql_catalog_location(self) -> SQLCatalogLocation:
        return SQLCatalogLocation.SQL_CL_START

    @property
    def expected_sql_catalog_name(self) -> Literal["Y", "N"]:
        return "Y"

    @property
    def expected_sql_catalog_name_separator(self) -> str:
        return "."

    @property
    def expected_sql_catalog_term(self) -> str:
        return "database"

    @property
    def expected_sql_catalog_usage(self) -> SQLCatalogUsage:
        return (
            SQLCatalogUsage.SQL_CU_DML_STATEMENTS
            | SQLCatalogUsage.SQL_CU_PROCEDURE_INVOCATION
            | SQLCatalogUsage.SQL_CU_TABLE_DEFINITION
        )

    @property
    def expected_sql_collation_seq(self) -> str:
        return "ISO 8859-1"

    @property
    def expected_sql_column_alias(self) -> Literal["Y", "N"]:
        return "Y"

    @property
    def expected_sql_concat_null_behavior(self) -> SQLConcatNullBehavior:
        return SQLConcatNullBehavior.SQL_CB_NULL

    @property
    def expected_sql_convert_bigint(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_binary(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_bit(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_char(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
            | SQLConvert.SQL_CVT_GUID
        )

    @property
    def expected_sql_convert_date(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_decimal(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_double(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_float(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_functions(self) -> SQLConvertFunctions:
        return SQLConvertFunctions.SQL_FN_CVT_CONVERT | SQLConvertFunctions.SQL_FN_CVT_CAST

    @property
    def expected_sql_convert_guid(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
            | SQLConvert.SQL_CVT_GUID
        )

    @property
    def expected_sql_convert_integer(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_interval_day_time(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_interval_year_month(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_longvarbinary(self) -> SQLConvert:
        return SQLConvert.SQL_CVT_BINARY | SQLConvert.SQL_CVT_VARBINARY | SQLConvert.SQL_CVT_LONGVARBINARY

    @property
    def expected_sql_convert_longvarchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_numeric(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_real(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_smallint(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_time(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_timestamp(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_tinyint(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_varbinary(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_varchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
            | SQLConvert.SQL_CVT_GUID
        )

    @property
    def expected_sql_convert_wchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
            | SQLConvert.SQL_CVT_GUID
        )

    @property
    def expected_sql_convert_wlongvarchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_wvarchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BINARY
            | SQLConvert.SQL_CVT_VARBINARY
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_LONGVARBINARY
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
            | SQLConvert.SQL_CVT_GUID
        )

    @property
    def expected_sql_create_assertion(self) -> SQLCreateAssertion:
        return SQLCreateAssertion(0)

    @property
    def expected_sql_correlation_name(self) -> SQLCorrelationName:
        return SQLCorrelationName.SQL_CN_ANY

    @property
    def expected_sql_create_character_set(self) -> SQLCreateCharacterSet:
        return SQLCreateCharacterSet(0)

    @property
    def expected_sql_create_collation(self) -> SQLCreateCollation:
        return SQLCreateCollation(0)

    @property
    def expected_sql_create_domain(self) -> SQLCreateDomain:
        return SQLCreateDomain(0)

    @property
    def expected_sql_create_schema(self) -> SQLCreateSchema:
        return SQLCreateSchema.SQL_CS_CREATE_SCHEMA | SQLCreateSchema.SQL_CS_AUTHORIZATION

    @property
    def expected_sql_create_table(self) -> SQLCreateTable:
        return SQLCreateTable.SQL_CT_CREATE_TABLE

    @property
    def expected_sql_create_translation(self) -> SQLCreateTranslation:
        return SQLCreateTranslation(0)

    @property
    def expected_sql_create_view(self) -> SQLCreateView:
        return SQLCreateView.SQL_CV_CREATE_VIEW | SQLCreateView.SQL_CV_CHECK_OPTION

    @property
    def expected_sql_cursor_commit_behavior(self) -> SQLCursorCommitBehavior:
        return SQLCursorCommitBehavior.SQL_CB_CLOSE

    @property
    def expected_sql_cursor_rollback_behavior(self) -> SQLCursorRollbackBehavior:
        return SQLCursorRollbackBehavior.SQL_CB_CLOSE

    @property
    def expected_sql_cursor_sensitivity(self) -> SQLCursorSensitivity:
        return SQLCursorSensitivity.SQL_SENSITIVE

    @property
    def expected_sql_data_source_name(self) -> str:
        return ""

    @property
    def expected_sql_data_source_read_only(self) -> Literal["Y", "N"]:
        return "N"

    @property
    def expected_sql_database_name(self) -> str:
        return "master"

    @property
    def expected_sql_datetime_literals(self) -> SQLDatetimeLiterals:
        return SQLDatetimeLiterals(0)

    @property
    def expected_sql_dbms_name(self) -> str:
        return "Microsoft SQL Server"

    @property
    def expected_sql_dbms_ver(self) -> str:
        return "17.00.5075"

    @property
    def expected_sql_ddl_index(self) -> SQLDdlIndex:
        return SQLDdlIndex.SQL_DI_CREATE_INDEX | SQLDdlIndex.SQL_DI_DROP_INDEX

    @property
    def expected_sql_default_txn_isolation(self) -> SQLTxnIsolationOption:
        return SQLTxnIsolationOption.SQL_TXN_READ_COMMITTED

    @property
    def expected_sql_driver_aware_pooling_supported(self) -> SQLDriverAwarePoolingSupported:
        return SQLDriverAwarePoolingSupported.SQL_DRIVER_AWARE_POOLING_CAPABLE


class SQLTablesWTest(BaseSQLTablesWTest):
    @property
    def expected_result_set_for_default_arguments(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "MSreplication_options",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "spt_fallback_db",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "spt_fallback_dev",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "spt_fallback_usg",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "spt_monitor",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_xe_action_map",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_xe_event_map",
                "TABLE_TYPE": "TABLE",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": "spt_values",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "CHECK_CONSTRAINTS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "COLUMN_DOMAIN_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "COLUMN_PRIVILEGES",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "COLUMNS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "CONSTRAINT_COLUMN_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "CONSTRAINT_TABLE_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "DOMAIN_CONSTRAINTS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "DOMAINS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "KEY_COLUMN_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "PARAMETERS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "REFERENTIAL_CONSTRAINTS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "ROUTINE_COLUMNS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "ROUTINES",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "SCHEMATA",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "SEQUENCES",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "TABLE_CONSTRAINTS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "TABLE_PRIVILEGES",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "TABLES",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "VIEW_COLUMN_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "VIEW_TABLE_USAGE",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": "VIEWS",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "all_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "all_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "all_parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "all_sql_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "all_views",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "allocation_units",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "assemblies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "assembly_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "assembly_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "assembly_references",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "assembly_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "asymmetric_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_databases_cluster",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_group_listener_ip_addresses",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_group_listeners",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_groups_cluster",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_read_only_routing_lists",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "availability_replicas",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "backup_devices",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "certificates",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "change_tracking_databases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "change_tracking_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "check_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_encryption_key_values",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_encryption_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_master_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_store_dictionaries",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_store_row_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_store_segments",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_type_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "column_xml_schema_collection_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "computed_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "configurations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "conversation_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "conversation_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "conversation_priorities",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "credentials",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "crypt_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "cryptographic_providers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "data_spaces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_audit_specification_details",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_audit_specifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_automatic_tuning_configurations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_automatic_tuning_mode",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_automatic_tuning_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_credentials",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_filestream_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_ledger_blocks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_ledger_digest_locations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_ledger_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_mirroring",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_mirroring_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_mirroring_witnesses",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_permissions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_principals",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_query_store_internal_state",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_query_store_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_recovery_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_role_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_scoped_configurations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "database_scoped_credentials",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "databases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "default_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "destination_data_spaces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_audit_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_audit_class_type_map",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_broker_activated_tasks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_broker_connections",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_broker_forwarded_messages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_broker_queue_monitors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cache_hit_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cache_size",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cache_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cdc_errors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cdc_log_scan_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_change_event_stream_errors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_change_event_stream_log_scan_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_change_feed_errors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_change_feed_log_scan_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_clr_appdomains",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_clr_loaded_assemblies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_clr_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_clr_tasks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cluster_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_column_encryption_enclave",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_column_encryption_enclave_operation_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_column_encryption_enclave_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_column_store_object_pool",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_cryptographic_provider_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_backup_lineage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_backups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_encryption_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_governance_sync_state",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_principal_assigned_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_principals",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_role_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_role_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_database_external_policy_roles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_column_store_row_group_operational_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_column_store_row_group_physical_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_data_pool_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_data_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_external_language_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_external_script_execution_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_file_space_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_fts_index_physical_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_index_usage_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_information_protection_label_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_internal_auto_tuning_create_index_recommendations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_internal_auto_tuning_recommendation_impact_query_metrics",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_internal_auto_tuning_recommendation_metrics",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_internal_auto_tuning_workflows",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_internal_automatic_tuning_version",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_log_space_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_logical_index_corruptions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_mirroring_auto_page_repair",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_mirroring_connections",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_mirroring_past_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_missing_index_details",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_missing_index_group_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_missing_index_group_stats_query",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_missing_index_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_partition_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_persisted_sku_features",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_rda_migration_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_rda_schema_update_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_script_level",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_session_space_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_storage_pool_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_storage_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_task_space_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_tuning_recommendations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_uncontained_entities",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_checkpoint_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_checkpoint_internals",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_checkpoint_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_gc_cycle_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_hash_index_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_index_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_memory_consumers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_nonclustered_index_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_object_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_table_memory_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_db_xtp_undeploy_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dist_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_distributed_exchange_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_databases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_pit_databases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_quality_clustering",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_quality_delta",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_quality_index",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_quality_row_group",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_resource_manager_abort_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_resource_manager_active_tran",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_tran_manager_abort_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_tran_manager_active_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_dw_tran_manager_commit_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_background_job_queue",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_background_job_queue_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_cached_plans",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_ce_feedback_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_compute_node_errors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_compute_node_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_compute_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_compute_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_connections",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_distributed_request_steps",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_distributed_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_distributed_sql_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_distributed_tasks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_dms_services",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_dms_workers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_external_operations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_external_work",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_function_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_procedure_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_memory_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_optimizer_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_optimizer_memory_gateways",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_parallel_workers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_profiles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_resource_semaphores",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_query_transformation_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_requests_history",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_session_wait_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_trigger_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_exec_valid_use_hints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_authentication",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_data_processed",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_governance_sync_state",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_governance_synchronizing_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_policy_cache",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_policy_excluded_role_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_provider_certificate_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_script_execution_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_script_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_external_script_resource_usage_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_filestream_file_io_handles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_filestream_file_io_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_filestream_non_transacted_handles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_active_catalogs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_fdhosts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_index_population",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_memory_buffers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_memory_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_outstanding_batches",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_population_ranges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_fts_semantic_similarity_population",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_ag_threads",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_auto_page_repair",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_automatic_seeding",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_availability_group_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_availability_replica_cluster_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_availability_replica_cluster_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_availability_replica_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_cached_database_replica_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_cached_replica_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_cluster",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_cluster_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_cluster_networks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_database_replica_cluster_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_database_replica_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_db_threads",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_instance_node_map",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_internal_availability_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_internal_availability_replicas",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_name_id_map",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hadr_physical_seeding_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hpc_device_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_hpc_thread_proxy_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_io_backup_tapes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_io_cluster_shared_drives",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_io_cluster_valid_path_names",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_io_network_traffic_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_io_pending_io_requests",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_logpool_hashentries",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_logpool_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_buffer_descriptors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_buffer_pool_extension_configuration",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_child_instances",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_cluster_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_cluster_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_dispatcher_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_dispatchers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_enumerate_fixed_drives",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_host_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_hosts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_job_object",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_latch_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_linux_cpu_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_linux_disk_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_linux_net_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_linux_vm_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_loaded_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_allocations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_allocations_filtered",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_broker_clerks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_brokers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_cache_clock_hands",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_cache_counters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_cache_entries",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_cache_hash_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_clerks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_health_history",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_node_access_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_nodes_processor_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_memory_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_nodes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_out_of_memory_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_parent_block_descriptors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_performance_counters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_process_memory",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_ring_buffers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_schedulers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_server_diagnostics_log_configurations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_spinlock_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_stacks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_sublatches",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_sys_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_sys_memory",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_tasks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_threads",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_virtual_address_dump",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_wait_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_waiting_tasks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_windows_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_worker_local_storage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_os_workers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_pal_processes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_pal_ring_buffers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_qn_subscriptions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_repl_articles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_repl_schemas",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_repl_tranhash",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_repl_traninfo",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_request_phases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_request_phases_exec_task_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_request_phases_task_group_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_configuration",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_external_resource_pool_affinity",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_external_resource_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_resource_pool_affinity",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_resource_pool_volumes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_resource_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_resource_governor_workload_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_accelerator_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_audit_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_principal_assigned_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_principals",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_role_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_role_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_external_policy_roles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_managed_identities",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_memory_dumps",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_registry",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_services",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_server_suspend_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tcp_listener_states",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_aborted_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_active_snapshot_database_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_active_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_commit_table",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_current_snapshot",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_current_transaction",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_database_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_distributed_transaction_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_global_recovery_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_global_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_global_transactions_enlistments",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_global_transactions_log",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_locks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_orphaned_distributed_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_persistent_version_store",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_persistent_version_store_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_session_transactions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_top_version_generators",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_transactions_snapshot",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_version_store",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_tran_version_store_space_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_map_values",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_object_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_packages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_session_event_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_session_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_session_object_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_session_targets",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xe_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_gc_queue_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_gc_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_system_memory_consumers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_threads",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_transaction_recent_rows",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "dm_xtp_transaction_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "edge_constraint_clauses",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "edge_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "endpoint_webmethods",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "event_notification_event_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "event_notifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "extended_procedures",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "extended_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_data_sources",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_file_formats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_classification_attributes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_classifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_classifications_mapping",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_sensitivity_classifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_sensitivity_labels",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_governance_sensitivity_labels_mapping",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_job_streams",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_language_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_languages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_libraries",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_libraries_installed",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_library_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_library_setup_errors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_models",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_stream_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_streaming_jobs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_streams",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_table_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_table_partitioning_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_table_schema_changed_mdsync",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "external_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "filegroups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "filetable_system_defined_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "filetables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "foreign_key_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "foreign_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_catalogs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_document_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_index_catalog_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_index_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_index_fragments",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_languages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_semantic_language_statistics_database",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_semantic_languages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_stoplists",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_stopwords",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "fulltext_system_stopwords",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "function_order_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "hash_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "http_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "identity_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "index_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "index_resumable_operations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "information_protection_label_mapping",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "internal_partitions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "internal_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "json_index_paths",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "json_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "key_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "key_encryptions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "ledger_column_history",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "ledger_table_history",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "linked_logins",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "login_token",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "masked_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "master_files",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "master_key_passwords",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "memory_optimized_tables_internal_attributes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "message_type_xml_schema_collection_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "messages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "module_assembly_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "numbered_procedure_parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "numbered_procedures",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "openkeys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "parameter_type_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "parameter_xml_schema_collection_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "partition_functions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "partition_parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "partition_range_values",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "partition_schemes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "partitions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "periods",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "plan_guides",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "procedures",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_context_settings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_plan",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_plan_feedback",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_plan_forcing_locations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_query",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_query_hints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_query_text",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_query_variant",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_replicas",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_runtime_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_runtime_stats_interval",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "query_store_wait_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "registered_search_properties",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "registered_search_property_lists",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "remote_data_archive_databases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "remote_data_archive_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "remote_logins",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "remote_service_bindings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_configuration",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_external_resource_pool_affinity",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_external_resource_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_resource_pool_affinity",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_resource_pools",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "resource_governor_workload_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "routes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "schemas",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "securable_classes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "security_policies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "security_predicates",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "selective_xml_index_namespaces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "selective_xml_index_paths",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sensitivity_classifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_assembly_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_audit_specification_details",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_audit_specifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_audits",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_notifications",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_session_actions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_session_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_session_fields",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_session_targets",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_event_sessions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_file_audits",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_memory_optimized_hybrid_buffer_pool_configuration",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_permissions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_principal_credentials",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_principals",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_role_members",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_sql_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_trigger_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "server_triggers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "servers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_broker_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_contract_message_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_contract_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_contracts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_message_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_queue_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "service_queues",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "services",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "soap_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "spatial_index_tessellations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "spatial_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "spatial_reference_systems",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sql_dependencies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sql_expression_dependencies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sql_logins",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sql_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "stats_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "symmetric_keys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "synonyms",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysaltfiles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscacheobjects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscharsets",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscolumn_store_segments_2020",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscolumns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscolumns_2019",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscomments",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysconfigures",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysconstraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscscontainers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscurconfigs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscursorcolumns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscursorrefs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscursors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syscursortables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysdatabase_principals_2021",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysdatabases",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysdepends",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysdevices",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysexternal_data_sources_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysexternal_data_sources_2017",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysexternal_file_formats_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysexternal_tables_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysfilegroups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysfiles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysforeignkeys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysfulltextcatalogs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysindexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysindexkeys",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syslanguages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syslockinfo",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syslogins",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysmembers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysmessages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysobjects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysoledbusers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysopentapes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysperfinfo",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "syspermissions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysprocesses",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysprotects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_context_settings_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_query_hints_2019",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_runtime_stats_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_runtime_stats_2017",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_runtime_stats_2019",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_runtime_stats_interval_2016",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysquery_store_wait_stats_2019",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysreferences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysremotelogins",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysserver_principals_2021",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysservers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_components_surface_area_configuration",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_internals_allocation_units",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_internals_partition_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_internals_partitions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_objects",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_sql_modules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "system_views",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "systypes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "sysusers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "table_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "tcp_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "time_zone_info",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_categories",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_event_bindings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trace_subclass_values",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "traces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "transmission_queue",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trigger_event_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trigger_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "triggers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "trusted_assemblies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "type_assembly_usages",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "user_token",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "vector_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "via_endpoints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "views",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_attributes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_collections",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_component_placements",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_components",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_elements",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_facets",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_model_groups",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_namespaces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_wildcard_namespaces",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": "xml_schema_wildcards",
                "TABLE_TYPE": "VIEW",
                "REMARKS": None,
            },
        ]

    @property
    def expected_result_set_for_all_catalog_names(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": "master",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "msdb",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": "tempdb",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
        ]

    @property
    def expected_result_set_for_all_schema_names(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "dbo",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "INFORMATION_SCHEMA",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "sys",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": None,
            },
        ]

    @property
    def expected_result_set_for_all_table_types(self) -> list[dict[str, str | None]]:
        return [
            {"TABLE_CAT": None, "TABLE_SCHEM": None, "TABLE_NAME": None, "TABLE_TYPE": "SYSTEM TABLE", "REMARKS": None},
            {"TABLE_CAT": None, "TABLE_SCHEM": None, "TABLE_NAME": None, "TABLE_TYPE": "TABLE", "REMARKS": None},
            {"TABLE_CAT": None, "TABLE_SCHEM": None, "TABLE_NAME": None, "TABLE_TYPE": "VIEW", "REMARKS": None},
        ]
