from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Definition(SdkBaseModel):
    """Exactly one member is set."""

    s3_location: Optional[str] = Field(default=UNSET, alias="s3Location")
    """The S3 bucket that contains the application definition."""

    content: Optional[str] = UNSET
    """The content of the application definition. This is a JSON object that contains the resource
    configuration/definitions that identify an application."""


class DefinitionDict(TypedDict):
    s3_location: NotRequired[str]
    content: NotRequired[str]
