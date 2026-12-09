from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PsDetailAttributes(SdkBaseModel):
    format: str
    """The format of the data set records."""

    encoding: str
    """The character set encoding of the data set."""


class PsDetailAttributesDict(TypedDict):
    format: str
    encoding: str
