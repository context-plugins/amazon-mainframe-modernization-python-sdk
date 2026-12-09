from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the exception field."""

    message: str
    """The message of the exception field."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
