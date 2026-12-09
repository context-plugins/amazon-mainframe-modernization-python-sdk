from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DeploymentSummary(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique identifier of the deployment."""

    application_id: str = Field(alias="applicationId")
    """The unique identifier of the application."""

    environment_id: str = Field(alias="environmentId")
    """The unique identifier of the runtime environment."""

    application_version: int = Field(alias="applicationVersion")
    """The version of the application."""

    status: str
    """The current status of the deployment."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the deployment was created."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""


class DeploymentSummaryDict(TypedDict):
    deployment_id: str
    application_id: str
    environment_id: str
    application_version: int
    status: str
    creation_time: RFC3339DateTime
    status_reason: NotRequired[str]
