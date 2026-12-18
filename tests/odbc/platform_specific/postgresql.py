from abc import ABC
from typing import Literal

import pytest

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import *
from odbcffi.odbc.types import HDBC
from tests.odbc.platform_specific.base import BaseSQLGetInfoWTest, BaseSQLTablesWTest


class SQLGetInfoWTest(BaseSQLGetInfoWTest, ABC):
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
        return SQLAggregateFunctions.SQL_AF_ALL

    @property
    def expected_sql_alter_domain(self) -> SQLAlterDomain:
        return SQLAlterDomain(0)

    @property
    def expected_sql_alter_table(self) -> SQLAlterTable:
        return (
            SQLAlterTable.SQL_AT_ADD_COLUMN
            | SQLAlterTable.SQL_AT_DROP_COLUMN
            | SQLAlterTable.SQL_AT_ADD_CONSTRAINT
            | SQLAlterTable.SQL_AT_ADD_COLUMN_SINGLE
            | SQLAlterTable.SQL_AT_DROP_COLUMN_CASCADE
            | SQLAlterTable.SQL_AT_DROP_COLUMN_RESTRICT
            | SQLAlterTable.SQL_AT_ADD_TABLE_CONSTRAINT
            | SQLAlterTable.SQL_AT_DROP_TABLE_CONSTRAINT_CASCADE
            | SQLAlterTable.SQL_AT_DROP_TABLE_CONSTRAINT_RESTRICT
            | SQLAlterTable.SQL_AT_CONSTRAINT_INITIALLY_DEFERRED
            | SQLAlterTable.SQL_AT_CONSTRAINT_INITIALLY_IMMEDIATE
            | SQLAlterTable.SQL_AT_CONSTRAINT_DEFERRABLE
        )

    @property
    def expected_sql_async_dbc_functions(self) -> SQLAsyncDbcFunctions:
        raise NotImplementedError

    @property
    def expected_sql_async_mode(self) -> SQLAsyncMode:
        return SQLAsyncMode.SQL_AM_NONE

    @property
    def expected_sql_batch_row_count(self) -> SQLBatchRowCount:
        return SQLBatchRowCount.SQL_BRC_EXPLICIT

    @property
    def expected_sql_batch_support(self) -> SQLBatchSupport:
        return SQLBatchSupport.SQL_BS_SELECT_EXPLICIT | SQLBatchSupport.SQL_BS_ROW_COUNT_EXPLICIT

    @property
    def expected_sql_bookmark_persistence(self) -> SQLBookmarkPersistence:
        return (
            SQLBookmarkPersistence.SQL_BP_DELETE
            | SQLBookmarkPersistence.SQL_BP_UPDATE
            | SQLBookmarkPersistence.SQL_BP_SCROLL
            | SQLBookmarkPersistence.SQL_BP_TRANSACTION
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
        return "catalog"

    @property
    def expected_sql_catalog_usage(self) -> SQLCatalogUsage:
        return SQLCatalogUsage.SQL_CU_DML_STATEMENTS

    @property
    def expected_sql_collation_seq(self) -> str:
        return ""

    @property
    def expected_sql_column_alias(self) -> Literal["Y", "N"]:
        return "Y"

    @property
    def expected_sql_concat_null_behavior(self) -> SQLConcatNullBehavior:
        return SQLConcatNullBehavior.SQL_CB_NON_NULL

    @property
    def expected_sql_convert_binary(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_functions(self) -> SQLConvertFunctions:
        return SQLConvertFunctions.SQL_FN_CVT_CONVERT

    @property
    def expected_sql_convert_guid(self) -> SQLConvert:
        raise NotImplementedError

    @property
    def expected_sql_convert_interval_day_time(self) -> SQLConvert:
        raise NotImplementedError

    @property
    def expected_sql_convert_interval_year_month(self) -> SQLConvert:
        raise NotImplementedError

    @property
    def expected_sql_convert_longvarbinary(self) -> SQLConvert:
        return SQLConvert.SQL_CVT_LONGVARBINARY

    @property
    def expected_sql_convert_tinyint(self) -> SQLConvert:
        return SQLConvert(0)

    @property
    def expected_sql_convert_varbinary(self) -> SQLConvert:
        return SQLConvert(0)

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
        return (
            SQLCreateTable.SQL_CT_CREATE_TABLE
            | SQLCreateTable.SQL_CT_GLOBAL_TEMPORARY
            | SQLCreateTable.SQL_CT_CONSTRAINT_INITIALLY_DEFERRED
            | SQLCreateTable.SQL_CT_CONSTRAINT_INITIALLY_IMMEDIATE
            | SQLCreateTable.SQL_CT_CONSTRAINT_DEFERRABLE
            | SQLCreateTable.SQL_CT_COLUMN_CONSTRAINT
            | SQLCreateTable.SQL_CT_COLUMN_DEFAULT
            | SQLCreateTable.SQL_CT_TABLE_CONSTRAINT
            | SQLCreateTable.SQL_CT_CONSTRAINT_NAME_DEFINITION
        )

    @property
    def expected_sql_create_translation(self) -> SQLCreateTranslation:
        return SQLCreateTranslation(0)

    @property
    def expected_sql_create_view(self) -> SQLCreateView:
        return SQLCreateView.SQL_CV_CREATE_VIEW

    @property
    def expected_sql_cursor_commit_behavior(self) -> SQLCursorCommitBehavior:
        return SQLCursorCommitBehavior.SQL_CB_PRESERVE

    @property
    def expected_sql_cursor_rollback_behavior(self) -> SQLCursorRollbackBehavior:
        return SQLCursorRollbackBehavior.SQL_CB_PRESERVE

    @property
    def expected_sql_cursor_sensitivity(self) -> SQLCursorSensitivity:
        raise NotImplementedError

    @property
    def expected_sql_data_source_name(self) -> str:
        return ""

    @property
    def expected_sql_data_source_read_only(self) -> Literal["Y", "N"]:
        return "N"

    @property
    def expected_sql_database_name(self) -> str:
        return "postgres"

    @property
    def expected_sql_datetime_literals(self) -> SQLDatetimeLiterals:
        raise NotImplementedError

    @property
    def expected_sql_dbms_name(self) -> str:
        return "PostgreSQL"

    @property
    def expected_sql_dbms_ver(self) -> str:
        return "19.0.0"

    @property
    def expected_sql_ddl_index(self) -> SQLDdlIndex:
        return SQLDdlIndex.SQL_DI_CREATE_INDEX | SQLDdlIndex.SQL_DI_DROP_INDEX

    @property
    def expected_sql_default_txn_isolation(self) -> SQLTxnIsolationOption:
        return SQLTxnIsolationOption.SQL_TXN_READ_COMMITTED

    @property
    def expected_sql_driver_aware_pooling_supported(self) -> SQLDriverAwarePoolingSupported:
        return SQLDriverAwarePoolingSupported.SQL_DRIVER_AWARE_POOLING_CAPABLE

    def test_sql_convert_guid(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_guid(driver_manager, hdbc_ro)

    def test_sql_convert_interval_day_time(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_interval_day_time(driver_manager, hdbc_ro)

    def test_sql_convert_interval_year_month(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_interval_year_month(driver_manager, hdbc_ro)

    def test_sql_cursor_sensitivity(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_cursor_sensitivity(driver_manager, hdbc_ro)

    def test_sql_datetime_literals(
        self,
        driver_manager: DriverManager,
        hdbc_ro: HDBC,
    ) -> None:
        # https://github.com/postgresql-interfaces/psqlodbc/blob/863a0e938dd50c7b68208484bdc3ef8b00735a92/info.c#L1057
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_datetime_literals(driver_manager, hdbc_ro)


class SQLGetInfoWTestForANSIDriver(SQLGetInfoWTest):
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
            | SQLConvert.SQL_CVT_BIGINT
        )

    @property
    def expected_sql_convert_bit(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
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
            | SQLConvert.SQL_CVT_BIGINT
        )

    @property
    def expected_sql_convert_date(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIMESTAMP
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_BIGINT
        )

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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
        )

    @property
    def expected_sql_convert_time(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_TIME
        )

    @property
    def expected_sql_convert_timestamp(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIMESTAMP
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_BIGINT
        )

    @property
    def expected_sql_convert_wchar(self) -> SQLConvert:
        raise NotImplementedError

    @property
    def expected_sql_convert_wlongvarchar(self) -> SQLConvert:
        raise NotImplementedError

    @property
    def expected_sql_convert_wvarchar(self) -> SQLConvert:
        raise NotImplementedError

    def test_sql_convert_wchar(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_wchar(driver_manager, hdbc_ro)

    def test_sql_convert_wlongvarchar(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_wlongvarchar(driver_manager, hdbc_ro)

    def test_sql_convert_wvarchar(self, driver_manager: DriverManager, hdbc_ro: HDBC) -> None:
        with pytest.raises(AssertionError, match=r"Unrecognized key passed to PGAPI_GetInfo."):
            super().test_sql_convert_wvarchar(driver_manager, hdbc_ro)


class SQLGetInfoWTestForUnicodeDriver(SQLGetInfoWTest):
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
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_bit(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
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
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_date(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_DATE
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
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
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_time(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_timestamp(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_CHAR
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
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
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_VARCHAR
            | SQLConvert.SQL_CVT_LONGVARCHAR
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )

    @property
    def expected_sql_convert_wchar(self) -> SQLConvert:
        return (
            SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_BIT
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
            SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_BIT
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
            SQLConvert.SQL_CVT_NUMERIC
            | SQLConvert.SQL_CVT_DECIMAL
            | SQLConvert.SQL_CVT_INTEGER
            | SQLConvert.SQL_CVT_SMALLINT
            | SQLConvert.SQL_CVT_FLOAT
            | SQLConvert.SQL_CVT_REAL
            | SQLConvert.SQL_CVT_DOUBLE
            | SQLConvert.SQL_CVT_BIT
            | SQLConvert.SQL_CVT_BIGINT
            | SQLConvert.SQL_CVT_DATE
            | SQLConvert.SQL_CVT_TIME
            | SQLConvert.SQL_CVT_TIMESTAMP
            | SQLConvert.SQL_CVT_WCHAR
            | SQLConvert.SQL_CVT_WLONGVARCHAR
            | SQLConvert.SQL_CVT_WVARCHAR
        )


class SQLTablesWTest(BaseSQLTablesWTest):
    @property
    def expected_result_set_for_default_arguments(self) -> list[dict[str, str | None]]:
        # Note: Requires `ShowSystemTables=1;` to be in the connection string.
        return [
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "_pg_foreign_data_wrappers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "_pg_foreign_servers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "_pg_foreign_table_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "_pg_foreign_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "_pg_user_mappings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "administrable_role_authorizations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "applicable_roles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "attributes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "character_sets",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "check_constraint_routine_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "check_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "collation_character_set_applicability",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "collations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "column_column_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "column_domain_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "column_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "column_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "column_udt_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "constraint_column_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "constraint_table_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "data_type_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "domain_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "domain_udt_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "domains",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "element_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "enabled_roles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_data_wrapper_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_data_wrappers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_server_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_servers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_table_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "foreign_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "information_schema_catalog_name",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "key_column_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "parameters",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "referential_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "role_column_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "role_routine_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "role_table_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "role_udt_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "role_usage_grants",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routine_column_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routine_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routine_routine_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routine_sequence_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routine_table_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "routines",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "schemata",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "sql_features",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "sql_implementation_info",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "sql_parts",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "sql_sizing",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "table_constraints",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "table_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "transforms",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "triggered_update_columns",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "triggers",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "udt_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "usage_privileges",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "user_defined_types",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "user_mapping_options",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "user_mappings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "view_column_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "view_routine_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "view_table_usage",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": "views",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_aggregate",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_aios",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_am",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_amop",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_amproc",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_attrdef",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_attribute",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_auth_members",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_authid",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_available_extension_versions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_available_extensions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_backend_memory_contexts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_cast",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_class",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_collation",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_config",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_constraint",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_conversion",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_cursors",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_database",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_db_role_setting",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_default_acl",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_depend",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_description",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_dsm_registry_allocations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_enum",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_event_trigger",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_extension",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_file_settings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_foreign_data_wrapper",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_foreign_server",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_foreign_table",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_group",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_hba_file_rules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ident_file_mappings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_index",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_inherits",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_init_privs",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_language",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_largeobject",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_largeobject_metadata",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_locks",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_matviews",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_namespace",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_opclass",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_operator",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_opfamily",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_parameter_acl",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_partitioned_table",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_policies",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_policy",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_prepared_statements",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_prepared_xacts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_proc",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_publication",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_publication_namespace",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_publication_rel",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_publication_sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_publication_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_range",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_replication_origin",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_replication_origin_status",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_replication_slots",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_rewrite",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_roles",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_rules",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_seclabel",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_seclabels",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_sequence",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_settings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shadow",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shdepend",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shdescription",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shmem_allocations",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shmem_allocations_numa",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_shseclabel",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_activity",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_all_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_all_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_archiver",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_autovacuum_scores",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_bgwriter",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_checkpointer",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_database",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_database_conflicts",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_gssapi",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_io",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_lock",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_analyze",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_basebackup",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_cluster",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_copy",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_create_index",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_repack",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_progress_vacuum",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_recovery",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_recovery_prefetch",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_replication",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_replication_slots",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_slru",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_ssl",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_subscription",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_subscription_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_sys_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_sys_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_user_functions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_user_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_user_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_wal",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_wal_receiver",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_xact_all_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_xact_sys_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_xact_user_functions",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stat_xact_user_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_all_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_all_sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_all_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_sys_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_sys_sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_sys_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_user_indexes",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_user_sequences",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statio_user_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statistic",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statistic_ext",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_statistic_ext_data",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stats",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stats_ext",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_stats_ext_exprs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_subscription",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_subscription_rel",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_tables",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_tablespace",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_timezone_abbrevs",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_timezone_names",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_transform",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_trigger",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ts_config",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ts_config_map",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ts_dict",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ts_parser",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_ts_template",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_type",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_user",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_user_mapping",
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_user_mappings",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_views",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": "pg_wait_events",
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
        ]

    @property
    def expected_result_set_for_all_catalog_names(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": "postgres",
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": "",
            },
        ]

    @property
    def expected_result_set_for_all_schema_names(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "information_schema",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "pg_catalog",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "pg_toast",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": "public",
                "TABLE_NAME": None,
                "TABLE_TYPE": None,
                "REMARKS": "",
            },
        ]

    @property
    def expected_result_set_for_all_table_types(self) -> list[dict[str, str | None]]:
        return [
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "MATVIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "VIEW",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "TABLE",
                "REMARKS": "",
            },
            {
                "TABLE_CAT": None,
                "TABLE_SCHEM": None,
                "TABLE_NAME": None,
                "TABLE_TYPE": "FOREIGN TABLE",
                "REMARKS": "",
            },
        ]
