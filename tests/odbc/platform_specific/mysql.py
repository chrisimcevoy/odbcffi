from typing import Literal

import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import *
from odbcffi.odbc.types import HDBC, HSTMT
from tests.odbc.platform_specific.base import BaseSQLGetInfoWTest, BaseSQLTablesWTest


class SQLGetInfoWTest(BaseSQLGetInfoWTest):
    @property
    def expected_sql_accessible_procedures(self) -> Literal["Y", "N"]:
        return "N"

    @property
    def expected_sql_accessible_tables(self) -> Literal["Y", "N"]:
        return "N"

    @property
    def expected_sql_active_environments(self) -> int:
        return 0

    @property
    def expected_sql_aggregate_functions(self) -> SQLAggregateFunctions:
        return (
            SQLAggregateFunctions.SQL_AF_AVG
            | SQLAggregateFunctions.SQL_AF_COUNT
            | SQLAggregateFunctions.SQL_AF_MAX
            | SQLAggregateFunctions.SQL_AF_MIN
            | SQLAggregateFunctions.SQL_AF_SUM
            | SQLAggregateFunctions.SQL_AF_DISTINCT
            | SQLAggregateFunctions.SQL_AF_ALL
        )

    @property
    def expected_sql_alter_domain(self) -> SQLAlterDomain:
        return SQLAlterDomain(0)

    @property
    def expected_sql_alter_table(self) -> SQLAlterTable:
        return SQLAlterTable.SQL_AT_ADD_COLUMN | SQLAlterTable.SQL_AT_DROP_COLUMN

    @property
    def expected_sql_async_dbc_functions(self) -> SQLAsyncDbcFunctions:
        return SQLAsyncDbcFunctions.SQL_ASYNC_DBC_NOT_CAPABLE

    @property
    def expected_sql_async_mode(self) -> SQLAsyncMode:
        return SQLAsyncMode.SQL_AM_NONE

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
        return SQLBookmarkPersistence.SQL_BP_DELETE | SQLBookmarkPersistence.SQL_BP_UPDATE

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
            | SQLCatalogUsage.SQL_CU_INDEX_DEFINITION
            | SQLCatalogUsage.SQL_CU_PRIVILEGE_DEFINITION
        )

    @property
    def expected_sql_collation_seq(self) -> str:
        # Different values for the ANSI & Unicode drivers.
        # See subclasses for values.
        raise NotImplementedError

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_binary(self) -> SQLConvert:
        return SQLConvert(0)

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_date(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_double(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_functions(self) -> SQLConvertFunctions:
        return SQLConvertFunctions(0)

    @property
    def expected_sql_convert_guid(self) -> SQLConvert:
        raise NotImplementedError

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
        return SQLConvert(0)

    @property
    def expected_sql_convert_longvarchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_time(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_timestamp(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_varbinary(self) -> SQLConvert:
        return SQLConvert(0)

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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_wlongvarchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_TINYINT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_correlation_name(self) -> SQLCorrelationName:
        return SQLCorrelationName.SQL_CN_DIFFERENT

    @property
    def expected_sql_create_assertion(self) -> SQLCreateAssertion:
        return SQLCreateAssertion(0)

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
        return SQLCreateSchema(0)

    @property
    def expected_sql_create_table(self) -> SQLCreateTable:
        return (
            SQLCreateTable.SQL_CT_CREATE_TABLE
            | SQLCreateTable.SQL_CT_COMMIT_DELETE
            | SQLCreateTable.SQL_CT_LOCAL_TEMPORARY
            | SQLCreateTable.SQL_CT_COLUMN_DEFAULT
            | SQLCreateTable.SQL_CT_COLUMN_COLLATION
        )

    @property
    def expected_sql_create_translation(self) -> SQLCreateTranslation:
        return SQLCreateTranslation(0)

    @property
    def expected_sql_create_view(self) -> SQLCreateView:
        return SQLCreateView.SQL_CV_CREATE_VIEW | SQLCreateView.SQL_CV_CHECK_OPTION | SQLCreateView.SQL_CV_CASCADED

    @property
    def expected_sql_cursor_commit_behavior(self) -> SQLCursorCommitBehavior:
        return SQLCursorCommitBehavior.SQL_CB_PRESERVE

    @property
    def expected_sql_cursor_rollback_behavior(self) -> SQLCursorRollbackBehavior:
        return SQLCursorRollbackBehavior.SQL_CB_PRESERVE

    @property
    def expected_sql_cursor_sensitivity(self) -> SQLCursorSensitivity:
        return SQLCursorSensitivity.SQL_UNSPECIFIED

    @property
    def expected_sql_data_source_name(self) -> str:
        return ""

    @property
    def expected_sql_data_source_read_only(self) -> Literal["Y", "N"]:
        return "N"

    def test_sql_convert_guid(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:
        with pytest.raises(AssertionError, match=r"Unsupported option: 173 to SQLGetInfo"):
            super().test_sql_convert_guid(driver_manager, hdbc_ro)

    @property
    def expected_sql_database_name(self) -> str:
        return "mysql"

    @property
    def expected_sql_datetime_literals(self) -> SQLDatetimeLiterals:
        return (
            SQLDatetimeLiterals.SQL_DL_SQL92_DATE
            | SQLDatetimeLiterals.SQL_DL_SQL92_TIME
            | SQLDatetimeLiterals.SQL_DL_SQL92_TIMESTAMP
        )

    @property
    def expected_sql_dbms_name(self) -> str:
        return "MySQL"

    @property
    def expected_sql_dbms_ver(self) -> str:
        return "26.10.0"

    @property
    def expected_sql_ddl_index(self) -> SQLDdlIndex:
        return SQLDdlIndex.SQL_DI_CREATE_INDEX | SQLDdlIndex.SQL_DI_DROP_INDEX

    @property
    def expected_sql_default_txn_isolation(self) -> SQLTxnIsolationOption:
        return SQLTxnIsolationOption(0)

    @property
    def expected_sql_driver_aware_pooling_supported(self) -> SQLDriverAwarePoolingSupported:
        return SQLDriverAwarePoolingSupported.SQL_DRIVER_AWARE_POOLING_CAPABLE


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

    def test_all_schema_names(self, driver_manager: DriverManager, hstmt_ro: HSTMT) -> None:
        with pytest.raises(
            AssertionError,
            match=r"Support for schemas is disabled by NO_SCHEMA option, but non-empty schema is specified.",
        ):
            super().test_all_schema_names(driver_manager, hstmt_ro)
