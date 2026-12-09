from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alternate_key import AlternateKey, AlternateKeyDict
from .primary_key import PrimaryKey, PrimaryKeyDict


class VsamDetailAttributes(SdkBaseModel):
    encoding: Optional[str] = UNSET
    """The character set used by the data set. Can be ASCII, EBCDIC, or unknown."""

    record_format: Optional[str] = Field(default=UNSET, alias="recordFormat")
    """The record format of the data set."""

    compressed: Optional[bool] = UNSET
    """Indicates whether indexes for this dataset are stored as compressed values. If you have a large data set
    (typically &gt; 100 Mb), consider setting this flag to True."""

    cache_at_startup: Optional[bool] = Field(default=UNSET, alias="cacheAtStartup")
    """If set to True, enforces loading the data set into cache before it’s used by the application."""

    primary_key: Optional[PrimaryKey] = Field(default=UNSET, alias="primaryKey")
    alternate_keys: Optional[list[AlternateKey]] = Field(default=UNSET, alias="alternateKeys")
    """The alternate key definitions, if any. A legacy dataset might not have any alternate key defined, but if those
    alternate keys definitions exist, provide them as some applications will make use of them."""


class VsamDetailAttributesDict(TypedDict):
    encoding: NotRequired[str]
    record_format: NotRequired[str]
    compressed: NotRequired[bool]
    cache_at_startup: NotRequired[bool]
    primary_key: NotRequired[PrimaryKeyDict]
    alternate_keys: NotRequired[list[AlternateKeyDict]]
