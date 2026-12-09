from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExternalLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3_location: Optional[str] = Field(default=UNSET, alias="s3Location")
    """The URI of the Amazon S3 bucket."""


class ExternalLocationDict(TypedDict):
    s3_location: NotRequired[str]
