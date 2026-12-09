from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset_org_attributes import DatasetOrgAttributes, DatasetOrgAttributesDict
from .record_length import RecordLength, RecordLengthDict


class DataSet(SdkBaseModel):
    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The storage type of the data set: database or file system. For Micro Focus, database corresponds to datastore and
    file system corresponds to EFS/FSX. For Blu Age, there is no support of file system and database corresponds to
    Blusam."""

    dataset_name: str = Field(alias="datasetName")
    """The logical identifier for a specific data set (in mainframe format)."""

    dataset_org: DatasetOrgAttributes = Field(alias="datasetOrg")
    """Exactly one member is set."""

    relative_path: Optional[str] = Field(default=UNSET, alias="relativePath")
    """The relative location of the data set in the database or file system."""

    record_length: RecordLength = Field(alias="recordLength")


class DataSetDict(TypedDict):
    storage_type: NotRequired[str]
    dataset_name: str
    dataset_org: DatasetOrgAttributesDict
    relative_path: NotRequired[str]
    record_length: RecordLengthDict
