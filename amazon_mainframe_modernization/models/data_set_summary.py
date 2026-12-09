from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataSetSummary(SdkBaseModel):
    data_set_name: str = Field(alias="dataSetName")
    """The name of the data set."""

    data_set_org: Optional[str] = Field(default=UNSET, alias="dataSetOrg")
    """The type of data set. The only supported value is VSAM."""

    format: Optional[str] = UNSET
    """The format of the data set."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the data set was created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedTime")
    """The last time the data set was updated."""

    last_referenced_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastReferencedTime")
    """The last time the data set was referenced."""


class DataSetSummaryDict(TypedDict):
    data_set_name: str
    data_set_org: NotRequired[str]
    format: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    last_referenced_time: NotRequired[RFC3339DateTime]
