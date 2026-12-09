from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PoAttributes(SdkBaseModel):
    format: str
    """The format of the data set records."""

    encoding: Optional[str] = UNSET
    """The character set encoding of the data set."""

    member_file_extensions: list[str] = Field(alias="memberFileExtensions")
    """An array containing one or more filename extensions, allowing you to specify which files to be included as PDS
    member."""


class PoAttributesDict(TypedDict):
    format: str
    encoding: NotRequired[str]
    member_file_extensions: list[str]
