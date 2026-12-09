from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApplicationResponse(SdkBaseModel):
    application_version: int = Field(alias="applicationVersion")
    """The new version of the application."""


class UpdateApplicationResponseDict(TypedDict):
    application_version: int
