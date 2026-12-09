from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateApplicationResponse(SdkBaseModel):
    application_arn: str = Field(alias="applicationArn")
    """The Amazon Resource Name (ARN) of the application."""

    application_id: str = Field(alias="applicationId")
    """The unique application identifier."""

    application_version: int = Field(alias="applicationVersion")
    """The version number of the application."""


class CreateApplicationResponseDict(TypedDict):
    application_arn: str
    application_id: str
    application_version: int
