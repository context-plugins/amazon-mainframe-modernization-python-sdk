from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateEnvironmentResponse(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The unique identifier of the runtime environment that was updated."""


class UpdateEnvironmentResponseDict(TypedDict):
    environment_id: str
