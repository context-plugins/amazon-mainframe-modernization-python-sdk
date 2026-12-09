from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScriptBatchJobIdentifier(SdkBaseModel):
    script_name: str = Field(alias="scriptName")
    """The name of the script containing the batch job definition."""


class ScriptBatchJobIdentifierDict(TypedDict):
    script_name: str
