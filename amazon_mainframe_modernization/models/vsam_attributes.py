from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alternate_key import AlternateKey, AlternateKeyDict
from .primary_key import PrimaryKey, PrimaryKeyDict


class VsamAttributes(SdkBaseModel):
    format: str
    """The record format of the data set."""

    encoding: Optional[str] = UNSET
    """The character set used by the data set. Can be ASCII, EBCDIC, or unknown."""

    compressed: Optional[bool] = UNSET
    """Indicates whether indexes for this dataset are stored as compressed values. If you have a large data set
    (typically &gt; 100 Mb), consider setting this flag to True."""

    primary_key: Optional[PrimaryKey] = Field(default=UNSET, alias="primaryKey")
    alternate_keys: Optional[list[AlternateKey]] = Field(default=UNSET, alias="alternateKeys")
    """The alternate key definitions, if any. A legacy dataset might not have any alternate key defined, but if those
    alternate keys definitions exist, provide them as some applications will make use of them."""


class VsamAttributesDict(TypedDict):
    format: str
    encoding: NotRequired[str]
    compressed: NotRequired[bool]
    primary_key: NotRequired[PrimaryKeyDict]
    alternate_keys: NotRequired[list[AlternateKeyDict]]
