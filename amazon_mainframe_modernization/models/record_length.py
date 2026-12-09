from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecordLength(SdkBaseModel):
    min: int
    """The minimum record length of a record."""

    max: int
    """The maximum record length. In case of fixed, both minimum and maximum are the same."""


class RecordLengthDict(TypedDict):
    min: int
    max: int
