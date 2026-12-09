from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApplicationSummary(SdkBaseModel):
    name: str
    """The name of the application."""

    description: Optional[str] = UNSET
    """The description of the application."""

    application_id: str = Field(alias="applicationId")
    """The unique identifier of the application."""

    application_arn: str = Field(alias="applicationArn")
    """The Amazon Resource Name (ARN) of the application."""

    application_version: int = Field(alias="applicationVersion")
    """The version of the application."""

    status: str
    """The status of the application."""

    engine_type: str = Field(alias="engineType")
    """The type of the target platform for this application."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the application was created."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The unique identifier of the runtime environment that hosts this application."""

    last_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStartTime")
    """The timestamp when you last started the application. Null until the application runs for the first time."""

    version_status: Optional[str] = Field(default=UNSET, alias="versionStatus")
    """Indicates the status of the latest version of the application."""

    deployment_status: Optional[str] = Field(default=UNSET, alias="deploymentStatus")
    """Indicates either an ongoing deployment or if the application has ever deployed successfully."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the role associated with the application."""


class ApplicationSummaryDict(TypedDict):
    name: str
    description: NotRequired[str]
    application_id: str
    application_arn: str
    application_version: int
    status: str
    engine_type: str
    creation_time: RFC3339DateTime
    environment_id: NotRequired[str]
    last_start_time: NotRequired[RFC3339DateTime]
    version_status: NotRequired[str]
    deployment_status: NotRequired[str]
    role_arn: NotRequired[str]
