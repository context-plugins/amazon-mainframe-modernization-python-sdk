from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_identifier import JobIdentifier, JobIdentifierDict


class S3BatchJobIdentifier(SdkBaseModel):
    bucket: str
    """The Amazon S3 bucket that contains the batch job definitions."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The key prefix that specifies the path to the folder in the S3 bucket that has the batch job definitions."""

    identifier: JobIdentifier
    """Exactly one member is set."""


class S3BatchJobIdentifierDict(TypedDict):
    bucket: str
    key_prefix: NotRequired[str]
    identifier: JobIdentifierDict
