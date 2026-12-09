from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateEnvironmentResponse(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The unique identifier of the runtime environment."""


class CreateEnvironmentResponseDict(TypedDict):
    environment_id: str
