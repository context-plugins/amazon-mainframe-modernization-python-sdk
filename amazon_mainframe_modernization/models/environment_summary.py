from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EnvironmentSummary(SdkBaseModel):
    name: str
    """The name of the runtime environment."""

    environment_arn: str = Field(alias="environmentArn")
    """The Amazon Resource Name (ARN) of a particular runtime environment."""

    environment_id: str = Field(alias="environmentId")
    """The unique identifier of a particular runtime environment."""

    instance_type: str = Field(alias="instanceType")
    """The instance type of the runtime environment."""

    status: str
    """The status of the runtime environment"""

    engine_type: str = Field(alias="engineType")
    """The target platform for the runtime environment."""

    engine_version: str = Field(alias="engineVersion")
    """The version of the runtime engine."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the runtime environment was created."""

    network_type: Optional[str] = Field(default=UNSET, alias="networkType")
    """The network type supported by the runtime environment."""


class EnvironmentSummaryDict(TypedDict):
    name: str
    environment_arn: str
    environment_id: str
    instance_type: str
    status: str
    engine_type: str
    engine_version: str
    creation_time: RFC3339DateTime
    network_type: NotRequired[str]
