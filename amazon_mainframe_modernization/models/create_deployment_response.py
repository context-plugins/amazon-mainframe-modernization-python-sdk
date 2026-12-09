from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDeploymentResponse(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique identifier of the deployment."""


class CreateDeploymentResponseDict(TypedDict):
    deployment_id: str
