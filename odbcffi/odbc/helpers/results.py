"""Functions for ODBC result set handling logic."""

from dataclasses import dataclass
from typing import Any

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import *
from odbcffi.odbc.ffi import (
    SQLBigIntPointer,
    SQLCharBuffer,
    SQLIntegerPointer,
    SQLLenPointer,
    SQLSmallIntEnumPointer,
    SQLSmallIntPointer,
    SQLULenPointer,
    SQLWCharBuffer,
)
from odbcffi.odbc.helpers.diagnostics import raise_odbc_error_from_diagnostics
from odbcffi.odbc.types import HSTMT

__all__ = ["ColumnDescription", "get_column_descriptions", "get_num_result_cols", "get_result_set"]


@dataclass(frozen=True, slots=True)
class ColumnDescription:
    """The description of a column in a result set, as obtained via SQLDescribeColW."""

    column_number: int
    column_name: str
    data_type: SQLDataType
    column_size: int
    decimal_digits: int
    nullable: Any  # TODO: enum this


def get_num_result_cols(driver_manager: DriverManager, statement_handle: HSTMT) -> int:
    """Return the number of columns in the current result set associated with the statement handle.

    :param driver_manager: The driver manager.
    :param statement_handle: The statement handle (HSTMT).
    :return: The number of columns in the current result set associated with the statement handle.
    """
    ptr = SQLSmallIntPointer()

    sql_return = driver_manager.sql_num_result_cols(statement_handle=statement_handle, column_count_ptr=ptr)

    match sql_return:
        case SQLReturn.SQL_SUCCESS:
            return ptr.dereference()
        case SQLReturn.SQL_SUCCESS_WITH_INFO:
            raise NotImplementedError
        case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
            raise_odbc_error_from_diagnostics(
                driver_manager=driver_manager,
                sql_return=sql_return,
                handle=statement_handle,
                handle_type=HandleType.SQL_HANDLE_STMT,
            )
        case SQLReturn.SQL_STILL_EXECUTING:
            raise NotImplementedError


def get_column_descriptions(
    driver_manager: DriverManager, statement_handle: HSTMT, num_cols: int | None = None
) -> list[ColumnDescription]:
    """Return a list of ColumnDescription objects about the current result set.

    :param driver_manager: The driver manager.
    :param statement_handle: The statement handle.
    :param num_cols: The number of columns to retrieve descriptions for. If None (the default), descriptions for all
        columns in the result set are returned.
    :return: A list of ColumnDescription objects about the current result set.
    """
    descriptions: list[ColumnDescription] = []

    if num_cols is None:
        num_cols = get_num_result_cols(driver_manager, statement_handle)

    if num_cols < 1:
        return descriptions

    column_name = SQLWCharBuffer(num_chars=512)
    name_length_ptr = SQLSmallIntPointer()
    data_type_ptr = SQLSmallIntEnumPointer(SQLDataType)
    column_size_ptr = SQLULenPointer()
    decimal_digits_ptr = SQLSmallIntPointer()
    nullable_ptr = SQLSmallIntEnumPointer(Nullable)

    i = 1

    while i <= num_cols:
        sql_return = driver_manager.sql_describe_col_w(
            statement_handle=statement_handle,
            column_number=i,
            column_name=column_name,
            name_length_ptr=name_length_ptr,
            data_type_ptr=data_type_ptr,
            column_size_ptr=column_size_ptr,
            decimal_digits_ptr=decimal_digits_ptr,
            nullable_ptr=nullable_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                description = ColumnDescription(
                    column_number=i,
                    column_name=column_name.decode(num_chars=name_length_ptr.dereference()),
                    data_type=data_type_ptr.dereference(),
                    column_size=column_size_ptr.dereference(),
                    decimal_digits=decimal_digits_ptr.dereference(),
                    nullable=nullable_ptr.dereference(),
                )
                descriptions.append(description)
                i += 1
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                column_name = SQLWCharBuffer(num_chars=name_length_ptr.dereference() + 1)
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=driver_manager,
                    sql_return=sql_return,
                    handle=statement_handle,
                    handle_type=HandleType.SQL_HANDLE_STMT,
                )
            case SQLReturn.SQL_STILL_EXECUTING:
                raise NotImplementedError

    return descriptions


def get_result_set(driver_manager: DriverManager, statement_handle: HSTMT) -> list[dict[str, Any]]:
    """Return the result set for a given statement handle.

    This method assumes there is only one result set.

    :param driver_manager: The DriverManager instance.
    :param statement_handle: The statement handle to retrieve the result set for.
    :return: The result set as a list of python dictionaries. Each dictionary represents a row in the result set, with
        keyed by column name.
    """
    rows: list[dict[str, Any]] = []

    num_cols = get_num_result_cols(driver_manager, statement_handle)

    if num_cols == 0:
        return rows

    column_descriptions = get_column_descriptions(driver_manager, statement_handle, num_cols)

    # TODO: Call SQLColAttribute to check if signed/unsigned for integer types

    while True:
        sql_return = driver_manager.sql_fetch(statement_handle=statement_handle)

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                pass
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                raise NotImplementedError
            case SQLReturn.SQL_STILL_EXECUTING:
                raise NotImplementedError
            case SQLReturn.SQL_NO_DATA:
                break
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                raise_odbc_error_from_diagnostics(
                    driver_manager=driver_manager,
                    sql_return=sql_return,
                    handle=statement_handle,
                    handle_type=HandleType.SQL_HANDLE_STMT,
                )

        row: dict[str, Any | None] = {}

        for column_description in column_descriptions:
            str_len_or_ind_pointer = SQLLenPointer()
            value: Any | None

            match column_description.data_type:
                case SQLDataType.SQL_BIGINT:
                    sqlbiginteger_ptr = SQLBigIntPointer()
                    sql_return = driver_manager.sql_get_data(
                        statement_handle=statement_handle,
                        col_or_param_num=column_description.column_number,
                        target_type=CDataType.SQL_C_SBIGINT,
                        target_value_ptr=sqlbiginteger_ptr,
                        str_len_or_ind_ptr=str_len_or_ind_pointer,
                    )
                    value = sqlbiginteger_ptr.dereference()
                case SQLDataType.SQL_INTEGER:
                    sqlinteger_ptr = SQLIntegerPointer()
                    sql_return = driver_manager.sql_get_data(
                        statement_handle=statement_handle,
                        col_or_param_num=column_description.column_number,
                        target_type=CDataType.SQL_C_SLONG,
                        target_value_ptr=sqlinteger_ptr,
                        str_len_or_ind_ptr=str_len_or_ind_pointer,
                    )
                    value = sqlinteger_ptr.dereference()
                case SQLDataType.SQL_SMALLINT:
                    sqlsmallint_ptr = SQLSmallIntPointer()
                    sql_return = driver_manager.sql_get_data(
                        statement_handle=statement_handle,
                        col_or_param_num=column_description.column_number,
                        target_type=CDataType.SQL_C_SLONG,
                        target_value_ptr=sqlsmallint_ptr,
                        str_len_or_ind_ptr=str_len_or_ind_pointer,
                    )
                    value = sqlsmallint_ptr.dereference()
                case SQLDataType.SQL_CHAR | SQLDataType.SQL_LONGVARCHAR | SQLDataType.SQL_VARCHAR:
                    char_buffer = SQLCharBuffer(num_chars=512)
                    sql_return = driver_manager.sql_get_data(
                        statement_handle=statement_handle,
                        col_or_param_num=column_description.column_number,
                        target_type=CDataType.SQL_C_CHAR,
                        target_value_ptr=char_buffer,
                        str_len_or_ind_ptr=str_len_or_ind_pointer,
                    )
                    str_len_or_ind = str_len_or_ind_pointer.dereference()
                    if str_len_or_ind >= 0:
                        value = char_buffer.decode(num_bytes=str_len_or_ind)
                    elif str_len_or_ind == SQLLenIndicator.SQL_NULL_DATA:
                        value = None
                    else:
                        raise NotImplementedError(SQLLenIndicator(str_len_or_ind).name)
                case SQLDataType.SQL_WCHAR | SQLDataType.SQL_WLONGVARCHAR | SQLDataType.SQL_WVARCHAR:
                    wchar_buffer = SQLWCharBuffer(num_chars=512)
                    sql_return = driver_manager.sql_get_data(
                        statement_handle=statement_handle,
                        col_or_param_num=column_description.column_number,
                        target_type=CDataType.SQL_C_WCHAR,
                        target_value_ptr=wchar_buffer,
                        str_len_or_ind_ptr=str_len_or_ind_pointer,
                    )
                    str_len_or_ind = str_len_or_ind_pointer.dereference()
                    if str_len_or_ind >= 0:
                        value = wchar_buffer.decode(num_bytes=str_len_or_ind)
                    elif str_len_or_ind == SQLLenIndicator.SQL_NULL_DATA:
                        value = None
                    else:
                        raise NotImplementedError(SQLLenIndicator(str_len_or_ind).name)
                case _:
                    raise NotImplementedError(f"sql_get_data for SQLDataType: {column_description.data_type.name}")

            if sql_return in (SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE):
                raise_odbc_error_from_diagnostics(
                    driver_manager=driver_manager,
                    sql_return=sql_return,
                    handle=statement_handle,
                    handle_type=HandleType.SQL_HANDLE_STMT,
                )

            row[column_description.column_name] = value

        rows.append(row)

    return rows
