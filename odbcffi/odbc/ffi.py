"""Contains the global cffi.FFI instance, the ODBC cdef and abstractions over cffi pointers and character arrays."""

import sys
from collections.abc import Sequence
from enum import IntEnum, IntFlag, StrEnum
from typing import Any, Final, Generic, Literal, TypeVar, cast, overload

from cffi import FFI as _FFI

from odbcffi.odbc.types import HDBC, HDESC, HENV, HSTMT

__all__ = [
    "FFI",
    "HDBCPointer",
    "HDESCPointer",
    "HENVPointer",
    "HSTMTPointer",
    "Pointer",
    "SQLBigIntPointer",
    "SQLCharBuffer",
    "SQLIntegerBitmaskPointer",
    "SQLIntegerPointer",
    "SQLLenPointer",
    "SQLSmallIntEnumPointer",
    "SQLSmallIntPointer",
    "SQLTinyIntPointer",
    "SQLUIntegerBitmaskPointer",
    "SQLUIntegerEnumPointer",
    "SQLUIntegerPointer",
    "SQLULenPointer",
    "SQLUSmallIntArray",
    "SQLUSmallIntEnumPointer",
    "SQLUSmallIntPointer",
    "SQLWCharBooleanBuffer",
    "SQLWCharBuffer",
    "SQLWCharSQLStateBuffer",
    "SQLWCharStrEnumBuffer",
    "encode_sqlwchar_buffer",
]


T = TypeVar("T")
TIntEnum = TypeVar("TIntEnum", bound=IntEnum)

FFI: Final = _FFI()
"""The global cffi.FFI instance used throughout the library."""

ODBC_CDEF: Final = r"""
typedef unsigned char       SQLCHAR;
typedef void*               SQLHANDLE;
typedef SQLHANDLE           SQLHENV;
typedef SQLHANDLE           SQLHDBC;
typedef SQLHANDLE           SQLHSTMT;
typedef SQLHANDLE           SQLHDESC;
typedef void *              SQLPOINTER;
typedef signed long long    SQLBIGINT;
typedef signed short int    SQLSMALLINT;
typedef signed int          SQLINTEGER;
typedef unsigned int        SQLUINTEGER;
typedef unsigned short int  SQLUSMALLINT;
typedef unsigned short int  SQLWCHAR;
typedef SQLSMALLINT         SQLRETURN;
typedef void*               SQLHWND;
typedef uintptr_t           SQLULEN;
typedef intptr_t            SQLLEN;

SQLRETURN SQLAllocHandle(
      SQLSMALLINT   HandleType,
      SQLHANDLE     InputHandle,
      SQLHANDLE *   OutputHandlePtr);

SQLRETURN SQLCloseCursor(
     SQLHSTMT     StatementHandle);

SQLRETURN SQLDescribeColW(
      SQLHSTMT       StatementHandle,
      SQLUSMALLINT   ColumnNumber,
      SQLWCHAR *     ColumnName,
      SQLSMALLINT    BufferLength,
      SQLSMALLINT *  NameLengthPtr,
      SQLSMALLINT *  DataTypePtr,
      SQLULEN *      ColumnSizePtr,
      SQLSMALLINT *  DecimalDigitsPtr,
      SQLSMALLINT *  NullablePtr);

SQLRETURN SQLDisconnect(
     SQLHDBC        ConnectionHandle);

SQLRETURN SQLDriverConnectW(
     SQLHDBC        ConnectionHandle,
     SQLHWND        WindowHandle,
     SQLWCHAR *     InConnectionString,
     SQLSMALLINT    StringLength1,
     SQLWCHAR *     OutConnectionString,
     SQLSMALLINT    BufferLength,
     SQLSMALLINT *  StringLength2Ptr,
     SQLUSMALLINT   DriverCompletion);

SQLRETURN SQLDriversW(
     SQLHENV         EnvironmentHandle,
     SQLUSMALLINT    Direction,
     SQLWCHAR *      DriverDescription,
     SQLSMALLINT     BufferLength1,
     SQLSMALLINT *   DescriptionLengthPtr,
     SQLWCHAR *      DriverAttributes,
     SQLSMALLINT     BufferLength2,
     SQLSMALLINT *   AttributesLengthPtr);

SQLRETURN SQLEndTran(
     SQLSMALLINT   HandleType,
     SQLHANDLE     Handle,
     SQLSMALLINT   CompletionType);

SQLRETURN SQLExecDirectW(
     SQLHSTMT     StatementHandle,
     SQLWCHAR *   StatementText,
     SQLINTEGER   TextLength);

SQLRETURN SQLFetch(
     SQLHSTMT     StatementHandle);

SQLRETURN SQLFreeHandle(
     SQLSMALLINT   HandleType,
     SQLHANDLE     Handle);

SQLRETURN SQLGetConnectAttrW(
     SQLHDBC        ConnectionHandle,
     SQLINTEGER     Attribute,
     SQLPOINTER     ValuePtr,
     SQLINTEGER     BufferLength,
     SQLINTEGER *   StringLengthPtr);

SQLRETURN SQLGetData(
      SQLHSTMT       StatementHandle,
      SQLUSMALLINT   Col_or_Param_Num,
      SQLSMALLINT    TargetType,
      SQLPOINTER     TargetValuePtr,
      SQLLEN         BufferLength,
      SQLLEN *       StrLen_or_IndPtr);

SQLRETURN SQLGetDiagRecA(
     SQLSMALLINT     HandleType,
     SQLHANDLE       Handle,
     SQLSMALLINT     RecNumber,
     SQLCHAR *       SQLState,
     SQLINTEGER *    NativeErrorPtr,
     SQLCHAR *       MessageText,
     SQLSMALLINT     BufferLength,
     SQLSMALLINT *   TextLengthPtr);

SQLRETURN SQLGetDiagRecW(
     SQLSMALLINT     HandleType,
     SQLHANDLE       Handle,
     SQLSMALLINT     RecNumber,
     SQLWCHAR *      SQLState,
     SQLINTEGER *    NativeErrorPtr,
     SQLWCHAR *      MessageText,
     SQLSMALLINT     BufferLength,
     SQLSMALLINT *   TextLengthPtr);

SQLRETURN SQLGetEnvAttr(
     SQLHENV        EnvironmentHandle,
     SQLINTEGER     Attribute,
     SQLPOINTER     ValuePtr,
     SQLINTEGER     BufferLength,
     SQLINTEGER *   StringLengthPtr);

SQLRETURN SQLGetFunctions(
     SQLHDBC           ConnectionHandle,
     SQLUSMALLINT      FunctionId,
     SQLUSMALLINT *    SupportedPtr);

SQLRETURN SQLGetInfoW(
     SQLHDBC         ConnectionHandle,
     SQLUSMALLINT    InfoType,
     SQLPOINTER      InfoValuePtr,
     SQLSMALLINT     BufferLength,
     SQLSMALLINT *   StringLengthPtr);

SQLRETURN SQLGetTypeInfoW(
     SQLHSTMT      StatementHandle,
     SQLSMALLINT   DataType);

SQLRETURN SQLNativeSqlW(
     SQLHDBC        ConnectionHandle,
     SQLWCHAR *     InStatementText,
     SQLINTEGER     TextLength1,
     SQLWCHAR *     OutStatementText,
     SQLINTEGER     BufferLength,
     SQLINTEGER *   TextLength2Ptr);

SQLRETURN SQLNumResultCols(
     SQLHSTMT        StatementHandle,
     SQLSMALLINT *   ColumnCountPtr);

SQLRETURN SQLRowCount(
      SQLHSTMT   StatementHandle,
      SQLLEN *   RowCountPtr);

SQLRETURN SQLSetConnectAttrW(
     SQLHDBC      ConnectionHandle,
     SQLINTEGER   Attribute,
     SQLPOINTER   ValuePtr,
     SQLINTEGER   StringLength);

SQLRETURN SQLSetEnvAttr(
     SQLHENV      EnvironmentHandle,
     SQLINTEGER   Attribute,
     SQLPOINTER   ValuePtr,
     SQLINTEGER   StringLength);

SQLRETURN SQLTablesW(
     SQLHSTMT       StatementHandle,
     SQLWCHAR *     CatalogName,
     SQLSMALLINT    NameLength1,
     SQLWCHAR *     SchemaName,
     SQLSMALLINT    NameLength2,
     SQLWCHAR *     TableName,
     SQLSMALLINT    NameLength3,
     SQLWCHAR *     TableType,
     SQLSMALLINT    NameLength4);
"""

FFI.cdef(ODBC_CDEF)


SQLWCHAR_SIZE: Final = FFI.sizeof("SQLWCHAR")
"""The size of SQLWCHAR in bytes."""


def __determine_sqlwchar_encoding() -> str:
    if SQLWCHAR_SIZE == 2:
        return "utf-16-le" if sys.byteorder == "little" else "utf-16-be"

    elif SQLWCHAR_SIZE == 4:
        return "utf-32-le" if sys.byteorder == "little" else "utf-32-be"
    else:
        raise RuntimeError(f"Unsupported SQLWCHAR size: {SQLWCHAR_SIZE}")


SQLWCHAR_ENCODING: Final = __determine_sqlwchar_encoding()
"""The Python codec name matching the runtime SQLWCHAR ABI."""

del __determine_sqlwchar_encoding


class Pointer(Generic[T]):
    """A Python abstraction over a cffi pointer.

    This allows us to mimic pointer arguments as used in the ODBC API in a way that is convenient for type annotations
    in Python.
    """

    def __init__(self, cdecl: str, init: Any = None) -> None:
        """Initialize the Pointer object.

        :param cdecl: The `cdecl` argument to be passed to `cffi.FFI.new()`.
        :param init: The `init` argument to be passed to `cffi.FFI.new()`.
        """
        self.cdata = FFI.new(cdecl, init)

    def dereference(self) -> T:
        """Return the value referenced by the cffi pointer."""
        return cast("T", self.cdata[0])


class HENVPointer(Pointer[HENV]):
    """A pointer to an ODBC environment handle (HENV)."""

    def __init__(self) -> None:
        """Initialize the object."""
        super().__init__("SQLHENV *")


class HDBCPointer(Pointer[HDBC]):
    """A pointer to an ODBC connection handle (HDBC)."""

    def __init__(self) -> None:
        """Initialize the object."""
        super().__init__("SQLHDBC *")


class HSTMTPointer(Pointer[HSTMT]):
    """A pointer to an ODBC statement handle (HSTMT)."""

    def __init__(self) -> None:
        """Initialize the object."""
        super().__init__("SQLHSTMT *")


class HDESCPointer(Pointer[HDESC]):
    """A pointer to an ODBC descriptor handle (HDESC)."""

    def __init__(self) -> None:
        """Initialize the object."""
        super().__init__("SQLHDESC *")


class SQLSmallIntPointer(Pointer[int]):
    """A pointer to an SQLSMALLINT."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLSMALLINT *")


class SQLTinyIntPointer(Pointer[int]):
    """A pointer to an SQLTINYINT."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLTINYINT *")


class SQLULenPointer(Pointer[int]):
    """A pointer to an SQLULEN."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLULEN *")


class SQLLenPointer(Pointer[int]):
    """A pointer to an SQLLEN."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLLEN *")


class SQLBigIntPointer(Pointer[int]):
    """A pointer to an SQLBIGINT."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLBIGINT *")


class SQLUSmallIntPointer(Pointer[int]):
    """A pointer to an SQLUSMALLINT."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLUSMALLINT *")


class SQLUIntegerPointer(Pointer[int]):
    """A pointer to an SQLUINTEGER."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLUINTEGER *")


class SQLIntegerPointer(Pointer[int]):
    """A pointer to an SQLINTEGER."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__("SQLINTEGER *")


class SQLSmallIntEnumPointer(Pointer[TIntEnum]):
    """A pointer to an SQLSMALLINT, mapped to an IntEnum."""

    def __init__(self, int_enum_type: type[TIntEnum]) -> None:
        """:param int_enum_type: The IntEnum to coerce the cffi pointer value to."""
        self.__int_enum_type: Final = int_enum_type
        super().__init__("SQLSMALLINT *")

    def dereference(self) -> TIntEnum:
        """Return the value referenced by the cffi pointer."""
        return self.__int_enum_type(self.cdata[0])


class SQLUSmallIntEnumPointer(Pointer[TIntEnum]):
    """A pointer to an SQLUSMALLINT, mapped to an IntEnum."""

    def __init__(self, int_enum_type: type[TIntEnum]) -> None:
        """:param int_enum_type: The IntEnum to coerce the cffi pointer value to."""
        self.__int_enum_type: Final = int_enum_type
        super().__init__("SQLUSMALLINT *")

    def dereference(self) -> TIntEnum:
        """Return the value referenced by the cffi pointer."""
        return self.__int_enum_type(self.cdata[0])


class SQLUIntegerEnumPointer(Pointer[TIntEnum]):
    """A pointer to an SQLUINTEGER, mapped to an IntEnum."""

    def __init__(self, int_enum_type: type[TIntEnum]) -> None:
        """:param int_enum_type: The IntEnum to coerce the cffi pointer value to."""
        self.__int_enum_type: Final = int_enum_type
        super().__init__("SQLUINTEGER *")

    def dereference(self) -> TIntEnum:
        """Return the value referenced by the cffi pointer."""
        return self.__int_enum_type(self.cdata[0])


TIntFlag = TypeVar("TIntFlag", bound=IntFlag)


class SQLIntegerBitmaskPointer(Pointer[TIntFlag]):
    """A pointer to an SQLINTEGER bitmask, mapped to an IntFlag."""

    def __init__(self, int_flag_type: type[TIntFlag]) -> None:
        """Initialise the object.

        :param int_flag_type: The IntFlag to coerce the cffi pointer value to.
        """
        self.__int_flag_type: Final = int_flag_type
        super().__init__("SQLINTEGER *")

    def dereference(self) -> TIntFlag:
        """Return the value referenced by the cffi pointer."""
        return self.__int_flag_type(self.cdata[0])


class SQLUIntegerBitmaskPointer(Pointer[TIntFlag]):
    """A pointer to an SQLUINTEGER bitmask, mapped to an IntFlag."""

    def __init__(self, int_flag_type: type[TIntFlag]) -> None:
        """Initialise the object.

        :param int_flag_type: The IntFlag to coerce the cffi pointer value to.
        """
        self.__int_flag_type: Final = int_flag_type
        super().__init__("SQLUINTEGER *")

    def dereference(self) -> TIntFlag:
        """Return the value referenced by the cffi pointer."""
        return self.__int_flag_type(self.cdata[0])


class SQLCharBuffer:
    """A SQLCHAR buffer."""

    def __init__(self, num_chars: int) -> None:
        """Initialise the SQLCHAR buffer.

        :param num_chars: The size of the buffer in characters. This must accommodate a null-termination character; for
            instance, if the length of the eventual Python string is expected to be 1, initialise the buffer with
            `num_chars=2`.
        """
        self.cdata = FFI.new("SQLCHAR[]", num_chars)

    def decode(self, num_bytes: int) -> str:
        """Return the decoded value from the cffi buffer.

        :param num_bytes: The number of bytes to read from the buffer.
        :return: The decoded string.
        """
        raw = bytes(self.cdata[0:num_bytes])
        return raw.decode()


class SQLWCharBuffer:
    """A SQLWCHAR buffer."""

    def __init__(self, num_chars: int) -> None:
        """Initialise the SQLWCHAR buffer.

        :param num_chars: The size of the buffer in characters. This must accommodate a null-termination character; for
            instance, if the length of the eventual Python string is expected to be 1, initialise the buffer with
            `num_chars=2`.
        """
        self.cdata = FFI.new("SQLWCHAR[]", num_chars)

    @overload
    def decode(self, *, num_chars: int) -> str: ...

    @overload
    def decode(self, *, num_bytes: int) -> str: ...

    def decode(self, *, num_bytes: int | None = None, num_chars: int | None = None) -> str:
        """Return the decoded value from the cffi buffer.

        :param num_bytes: The number of bytes to read from the buffer.
        :param num_chars: The number of characters to read from the buffer.
        :return: The decoded string.
        """
        if num_bytes is not None:
            return decode_sqlwchar_buffer(self.cdata, num_bytes=num_bytes)
        if num_chars is not None:
            return decode_sqlwchar_buffer(self.cdata, num_chars=num_chars)
        raise ValueError("One of num_bytes or num_chars must be specified.")


class SQLWCharSQLStateBuffer(SQLWCharBuffer):
    """A SQLWCharBuffer sized to accommodate a SQLSTATE code."""

    def __init__(self) -> None:
        """Initialise the SQLStateBuffer object."""
        # 5 wide chars + 1 null terminator
        super().__init__(num_chars=6)


class SQLWCharBooleanBuffer(SQLWCharBuffer):
    """A SQLWCHAR buffer, sized to accommodate a literal "Y" or "N" wide character string."""

    def __init__(self) -> None:
        """Initialise the object."""
        super().__init__(num_chars=2)

    def decode(self, *, num_bytes: int | None = None, num_chars: int | None = None) -> Literal["Y", "N"]:
        """Return the decoded value from the cffi buffer.

        :param num_bytes: The number of bytes to read from the buffer.
        :param num_chars: The number of characters to read from the buffer.
        :return: The decoded string; either "Y" or "N".
        """
        if num_bytes is not None:
            return cast("Literal['Y', 'N']", super().decode(num_bytes=num_bytes))
        if num_chars is not None:
            return cast("Literal['Y', 'N']", super().decode(num_chars=num_chars))
        raise ValueError("One of num_bytes or num_chars must be specified.")


TStrEnum = TypeVar("TStrEnum", bound=StrEnum)


class SQLWCharStrEnumBuffer(SQLWCharBuffer, Generic[TStrEnum]):
    """A SQLWCHAR buffer, mapped to a Python StrEnum."""

    def __init__(self, str_enum_type: type[TStrEnum]) -> None:
        """Initialise the object."""
        self.__str_enum_type: Final = str_enum_type
        super().__init__(num_chars=2)

    def decode(self, *, num_bytes: int | None = None, num_chars: int | None = None) -> TStrEnum:
        """Return the decoded value from the cffi buffer as a StrEnum.

        :param num_bytes: The number of bytes to read from the buffer.
        :param num_chars: The number of characters to read from the buffer.
        :return: The decoded string as a StrEnum.
        """
        if num_bytes is not None:
            return self.__str_enum_type(super().decode(num_bytes=num_bytes))
        if num_chars is not None:
            return self.__str_enum_type(super().decode(num_chars=num_chars))
        raise ValueError("One of num_bytes or num_chars must be specified.")


class SQLUSmallIntArray(Pointer[Sequence[int]]):
    """A pointer to an SQLUSMALLINT array."""

    def __init__(self, length: int) -> None:
        """Initialise the object.

        :param length: The length of the array.
        :raise ValueError: If the length of the array is negative.
        """
        if length < 0:
            raise ValueError("The length of the array must be a non-negative integer.")
        self.__length: Final = length
        super().__init__("SQLUSMALLINT[]", length)

    def dereference(self) -> Sequence[int]:
        """Return the value referenced by the cffi pointer."""
        return tuple(self.cdata[i] for i in range(self.__length))


# TODO: Consider changing `buffer` to be of type `SQLWCharBuffer`
@overload
def decode_sqlwchar_buffer(buffer: Any, *, num_bytes: int) -> str: ...
@overload
def decode_sqlwchar_buffer(buffer: Any, *, num_chars: int) -> str: ...
def decode_sqlwchar_buffer(buffer: Any, *, num_bytes: int | None = None, num_chars: int | None = None) -> str:
    """Decode a wide-character ODBC buffer into a Python string.

    ODBC functions variously provide buffer lengths in either bytes (for example SQLGetInfoW) or characters (for
    example SQLGetDiagRecW).

    Exactly one of ``num_bytes`` or ``num_chars`` must be provided.

    :param buffer: The SQLWCHAR buffer to decode.
    :param num_bytes: The number of bytes to read from the buffer.
    :param num_chars: The number of characters to read from the buffer.
    :return: The decoded Python string.
    """
    if num_bytes is not None:
        if num_chars is not None:
            raise ValueError("Only one of num_bytes and num_chars can be provided.")
    else:
        if num_chars is None:
            raise ValueError("One of num_bytes or num_chars must be provided.")

        if num_chars < 0:
            raise ValueError("num_chars cannot be negative")

        if num_chars == 0:
            return ""

        num_bytes = num_chars * SQLWCHAR_SIZE

    if num_bytes < 0:
        raise ValueError("num_bytes cannot be negative")

    if num_bytes == 0:
        return ""

    if num_bytes % SQLWCHAR_SIZE != 0:
        raise ValueError(f"num_bytes ({num_bytes}) must be a multiple of sizeof(SQLWCHAR) ({SQLWCHAR_SIZE})")

    if (buffer_len := FFI.sizeof(buffer)) < num_bytes:
        raise ValueError(f"num_bytes ({num_bytes}) exceeds buffer length ({buffer_len})")

    raw: bytes = FFI.buffer(buffer, num_bytes)[:]
    return raw.decode(SQLWCHAR_ENCODING)


def encode_sqlwchar_buffer(s: str) -> Any:
    """Convert a Python string into a NUL-terminated SQLWCHAR buffer.

    Encodes using the runtime SQLWCHAR ABI (2-byte or 4-byte code units),
    appends a single wide-character NUL terminator, and returns a
    ``SQLWCHAR[]`` buffer suitable for passing to ODBC W APIs.
    """
    # Encode string
    payload = s.encode(SQLWCHAR_ENCODING)

    # Append a single wide NUL (size depends on SQLWCHAR)
    terminator = b"\x00" * SQLWCHAR_SIZE

    payload += terminator

    # Sanity check
    if len(payload) % SQLWCHAR_SIZE != 0:
        raise ValueError(f"Encoded buffer length ({len(payload)}) is not a multiple of SQLWCHAR size ({SQLWCHAR_SIZE})")

    # Number of SQLWCHAR elements
    n_wchars = len(payload) // SQLWCHAR_SIZE

    buf = FFI.new(f"SQLWCHAR[{n_wchars}]")
    FFI.memmove(buf, payload, len(payload))

    return buf
