from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileBatchJobIdentifier(SdkBaseModel):
    file_name: str = Field(alias="fileName")
    """The file name for the batch job identifier."""

    folder_path: Optional[str] = Field(default=UNSET, alias="folderPath")
    """The relative path to the file name for the batch job identifier."""


class FileBatchJobIdentifierDict(TypedDict):
    file_name: str
    folder_path: NotRequired[str]
