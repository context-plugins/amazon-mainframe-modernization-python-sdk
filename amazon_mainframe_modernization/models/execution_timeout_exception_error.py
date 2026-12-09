from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExecutionTimeoutExceptionError(SdkBaseModel):
    message: str


class ExecutionTimeoutExceptionErrorDict(TypedDict):
    message: str
