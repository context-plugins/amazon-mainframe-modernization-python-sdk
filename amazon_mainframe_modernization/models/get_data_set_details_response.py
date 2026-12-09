from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dataset_detail_org_attributes import DatasetDetailOrgAttributes, DatasetDetailOrgAttributesDict


class GetDataSetDetailsResponse(SdkBaseModel):
    data_set_name: str = Field(alias="dataSetName")
    """The name of the data set."""

    data_set_org: Optional[DatasetDetailOrgAttributes] = Field(default=UNSET, alias="dataSetOrg")
    """Exactly one member is set."""

    record_length: Optional[int] = Field(default=UNSET, alias="recordLength")
    """The length of records in the data set."""

    location: Optional[str] = UNSET
    """The location where the data set is stored."""

    blocksize: Optional[int] = UNSET
    """The size of the block on disk."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the data set was created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTime")
    """The last time the data set was updated."""

    last_referenced_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastReferencedTime")
    """The last time the data set was referenced."""

    file_size: Optional[int] = Field(default=UNSET, alias="fileSize")
    """File size of the dataset."""


class GetDataSetDetailsResponseDict(TypedDict):
    data_set_name: str
    data_set_org: NotRequired[DatasetDetailOrgAttributesDict]
    record_length: NotRequired[int]
    location: NotRequired[str]
    blocksize: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    last_referenced_time: NotRequired[RFC3339DateTime]
    file_size: NotRequired[int]
