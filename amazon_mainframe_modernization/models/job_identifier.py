from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """The name of the file that contains the batch job definition."""

    script_name: Optional[str] = Field(default=UNSET, alias="scriptName")
    """The name of the script that contains the batch job definition."""


class JobIdentifierDict(TypedDict):
    file_name: NotRequired[str]
    script_name: NotRequired[str]
