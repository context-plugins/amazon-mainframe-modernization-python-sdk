from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApplicationVersionSummary(SdkBaseModel):
    application_version: int = Field(alias="applicationVersion")
    """The application version."""

    status: str
    """The status of the application."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the application version was created."""


class ApplicationVersionSummaryDict(TypedDict):
    application_version: int
    status: str
    status_reason: NotRequired[str]
    creation_time: RFC3339DateTime
