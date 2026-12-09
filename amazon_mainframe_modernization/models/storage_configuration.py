from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .efs_storage_configuration import EfsStorageConfiguration, EfsStorageConfigurationDict
from .fsx_storage_configuration import FsxStorageConfiguration, FsxStorageConfigurationDict


class StorageConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    efs: Optional[EfsStorageConfiguration] = UNSET
    fsx: Optional[FsxStorageConfiguration] = UNSET


class StorageConfigurationDict(TypedDict):
    efs: NotRequired[EfsStorageConfigurationDict]
    fsx: NotRequired[FsxStorageConfigurationDict]
