from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlternateKey(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the alternate key."""

    offset: int
    """A positive integer value representing the offset to mark the start of the alternate key part in the record byte
    array."""

    length: int
    """A strictly positive integer value representing the length of the alternate key."""

    allow_duplicates: Optional[bool] = Field(default=UNSET, alias="allowDuplicates")
    """Indicates whether the alternate key values are supposed to be unique for the given data set."""


class AlternateKeyDict(TypedDict):
    name: NotRequired[str]
    offset: int
    length: int
    allow_duplicates: NotRequired[bool]
