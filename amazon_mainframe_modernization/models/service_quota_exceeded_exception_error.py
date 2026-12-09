from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource that is exceeding the quota limit."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of resource that is exceeding the quota limit for Amazon Web Services Mainframe Modernization."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """A code that identifies the service that the exceeded quota belongs to."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The identifier of the exceeded quota."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
