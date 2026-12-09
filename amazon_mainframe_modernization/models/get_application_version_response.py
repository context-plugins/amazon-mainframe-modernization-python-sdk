from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetApplicationVersionResponse(SdkBaseModel):
    name: str
    """The name of the application version."""

    application_version: int = Field(alias="applicationVersion")
    """The specific version of the application."""

    description: Optional[str] = UNSET
    """The application description."""

    definition_content: str = Field(alias="definitionContent")
    """The content of the application definition. This is a JSON object that contains the resource configuration and
    definitions that identify an application."""

    status: str
    """The status of the application version."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the application version was created."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""


class GetApplicationVersionResponseDict(TypedDict):
    name: str
    application_version: int
    description: NotRequired[str]
    definition_content: str
    status: str
    creation_time: RFC3339DateTime
    status_reason: NotRequired[str]
