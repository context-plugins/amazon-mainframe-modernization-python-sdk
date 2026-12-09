from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileBatchJobDefinition(SdkBaseModel):
    file_name: str = Field(alias="fileName")
    """The name of the file containing the batch job definition."""

    folder_path: Optional[str] = Field(default=UNSET, alias="folderPath")
    """The path to the file containing the batch job definition."""


class FileBatchJobDefinitionDict(TypedDict):
    file_name: str
    folder_path: NotRequired[str]
