from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrimaryKey(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name for the Primary Key."""

    offset: int
    """A positive integer value representing the offset to mark the start of the primary key in the record byte
    array."""

    length: int
    """A strictly positive integer value representing the length of the primary key."""


class PrimaryKeyDict(TypedDict):
    name: NotRequired[str]
    offset: int
    length: int
