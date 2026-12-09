from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeployedVersionSummary(SdkBaseModel):
    application_version: int = Field(alias="applicationVersion")
    """The version of the deployed application."""

    status: str
    """The status of the deployment."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""


class DeployedVersionSummaryDict(TypedDict):
    application_version: int
    status: str
    status_reason: NotRequired[str]
