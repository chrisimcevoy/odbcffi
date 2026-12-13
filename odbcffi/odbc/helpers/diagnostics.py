"""Functions for ODBC diagnostics handling logic."""

from dataclasses import dataclass
from typing import Literal, NoReturn

from odbcffi.odbc.driver_manager import DriverManager
from odbcffi.odbc.enums import HandleType, SQLReturn
from odbcffi.odbc.errors import ODBCError
from odbcffi.odbc.ffi import SQLIntegerPointer, SQLSmallIntPointer, SQLWCharBuffer, SQLWCharSQLStateBuffer
from odbcffi.odbc.types import HDBC, HDESC, HENV, HSTMT

__all__ = [
    "Diagnostic",
    "get_diagnostics",
    "raise_odbc_error_from_diagnostics",
]


@dataclass(frozen=True, slots=True)
class Diagnostic:
    """Information from a diagnostic record obtained via SQLGetDiagRecW."""

    sql_state: str
    native_error: int
    message: str


def get_diagnostics(
    driver_manager: DriverManager, handle: HENV | HDBC | HSTMT | HDESC, handle_type: HandleType
) -> list[Diagnostic]:
    """Return a list of Diagnostics as obtained via SQLGetDiagRecW.

    :param driver_manager: The driver manager with which to call SQLGetDiagRecW.
    :param handle: The handle to gather diagnostics for.
    :param handle_type: The type of handle.
    :return: A list of Diagnostics obtained via SQLGetDiagRecW.
    """
    rec_number = 1
    sql_state_buffer = SQLWCharSQLStateBuffer()
    native_error_ptr = SQLIntegerPointer()
    message_text = SQLWCharBuffer(num_chars=100)
    text_length_ptr = SQLSmallIntPointer()

    diagnostics = []

    while True:
        sql_return = driver_manager.sql_get_diag_rec_w(
            handle_type=handle_type,
            handle=handle,
            rec_number=rec_number,
            sql_state=sql_state_buffer,
            native_error_ptr=native_error_ptr,
            message_text=message_text,
            text_length_ptr=text_length_ptr,
        )

        match sql_return:
            case SQLReturn.SQL_SUCCESS:
                # The function successfully returned diagnostic information.
                diagnostic = Diagnostic(
                    sql_state=sql_state_buffer.decode(num_chars=5),
                    native_error=native_error_ptr.dereference(),
                    message=message_text.decode(num_chars=text_length_ptr.dereference()),
                )
                diagnostics.append(diagnostic)
                rec_number += 1
            case SQLReturn.SQL_SUCCESS_WITH_INFO:
                # The *MessageText buffer was too small to hold the requested diagnostic message.
                # No diagnostic records were generated. To determine that a truncation occurred,
                # the application must compare BufferLength to the actual number of bytes available,
                # which is written to *TextLengthPtr.
                message_text = SQLWCharBuffer(num_chars=text_length_ptr.dereference() + 1)
            case SQLReturn.SQL_NO_DATA:
                # RecNumber was greater than the number of diagnostic records that existed for the
                # handle specified in Handle. The function also returns SQL_NO_DATA for any positive
                # RecNumber if there are no diagnostic records for Handle.
                return diagnostics
            case SQLReturn.SQL_ERROR | SQLReturn.SQL_INVALID_HANDLE:
                # SQLGetDiagRec does not post diagnostic records for itself. It uses the following
                # return values to report the outcome of its own execution:
                #
                # SQL_ERROR - one of the following occurred:
                # - RecNumber was negative or 0.
                # - BufferLength was less than zero.
                # - When using asynchronous notification, the asynchronous operation on the handle
                #   was not complete.
                #
                # SQL_INVALID_HANDLE - The handle indicated by HandleType and Handle was not a valid handle.
                return diagnostics


def raise_odbc_error_from_diagnostics(
    driver_manager: DriverManager,
    sql_return: Literal[SQLReturn.SQL_ERROR, SQLReturn.SQL_INVALID_HANDLE],
    handle: HENV | HDBC | HSTMT | HDESC,
    handle_type: HandleType,
) -> NoReturn:
    """Raise ``ODBCError`` for fatal SQLReturn values, i.e. SQL_ERROR or SQL_INVALID_HANDLE.

    ODBC diagnostics will be included in the error message if they are available from the driver manager.

    :param driver_manager: The driver manager to use for diagnostics.
    :param sql_return: The return code from a call to an underlying driver manager function.
    :param handle: The Handle object involved in the function call.
    :param handle_type: The type of the handle object involved in the function call.
    :raise ODBCError: The ODBC error, with ODBC diagnostics if available.
    """
    try:
        diagnostics = get_diagnostics(
            driver_manager=driver_manager,
            handle=handle,
            handle_type=handle_type,
        )
    except Exception as diag_error:
        raise ODBCError(
            message_text=f"ODBC call failed with {sql_return.name}, and SQLGetDiagRecW also failed.",
            return_code=sql_return,
        ) from diag_error

    if not diagnostics:
        raise ODBCError(
            message_text="ODBC call failed without diagnostic information",
            return_code=sql_return,
        )

    # TODO: We only use the zeroth diagnostic. Can/should we use them all?
    #  ExceptionGroup isn't quite right as all the diagnostics contain
    #  information about the same error, not about distinct errors that
    #  coincided.
    diagnostic = diagnostics[0]

    raise ODBCError(
        sql_state=diagnostic.sql_state,
        native_error=diagnostic.native_error,
        message_text=diagnostic.message,
        return_code=sql_return,
    )
