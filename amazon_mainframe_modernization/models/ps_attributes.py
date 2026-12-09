from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PsAttributes(SdkBaseModel):
    format: str
    """The format of the data set records."""

    encoding: Optional[str] = UNSET
    """The character set encoding of the data set."""


class PsAttributesDict(TypedDict):
    format: str
    encoding: NotRequired[str]
