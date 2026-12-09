from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScriptBatchJobDefinition(SdkBaseModel):
    script_name: str = Field(alias="scriptName")
    """The name of the script containing the batch job definition."""


class ScriptBatchJobDefinitionDict(TypedDict):
    script_name: str
