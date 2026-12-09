from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The identifier of the service that the throttled request was made to."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The identifier of the throttled request."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds to wait before retrying the request."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
