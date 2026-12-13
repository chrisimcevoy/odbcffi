"""Python ports of ODBC macros."""

from collections.abc import Sequence

from odbcffi.odbc.enums import SQLApi

__all__ = ["sql_func_exists"]


def sql_func_exists(functions: Sequence[int], function: SQLApi) -> bool:
    """Return True if the `functions` bitmap indicates that the driver supports the ODBC function `function`.

    This function is a Python equivalent to the SQL_FUNC_EXISTS macro which C programmers use after calling
    SQLGetFunctions with SQL_API_ODBC3_ALL_FUNCTIONS.

    :param functions: The 4000-bit bitmap returned by calling `DriverManager.sql_get_functions` with
        `SQLApi.SQL_API_ODBC3_ALL_FUNCTIONS`.
    :param function: The SQLApi representing the specific ODBC function.
    :return: A bool indicating whether the specific ODBC function is supported by the driver.
    """
    word_index = function >> 4
    word = functions[word_index]

    bit_index = 1 << (function & 0x000F)

    return (word & bit_index) != 0
