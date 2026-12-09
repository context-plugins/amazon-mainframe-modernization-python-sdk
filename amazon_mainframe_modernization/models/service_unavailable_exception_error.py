from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceUnavailableExceptionError(SdkBaseModel):
    message: str


class ServiceUnavailableExceptionErrorDict(TypedDict):
    message: str
