from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FsxStorageConfiguration(SdkBaseModel):
    file_system_id: str = Field(alias="fileSystemId")
    """The file system identifier."""

    mount_point: str = Field(alias="mountPoint")
    """The mount point for the file system."""


class FsxStorageConfigurationDict(TypedDict):
    file_system_id: str
    mount_point: str
