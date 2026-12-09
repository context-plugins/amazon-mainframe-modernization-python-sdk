from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExecutionTimeoutException(SdkBaseModel):
    message: str


class ExecutionTimeoutExceptionDict(TypedDict):
    message: str
