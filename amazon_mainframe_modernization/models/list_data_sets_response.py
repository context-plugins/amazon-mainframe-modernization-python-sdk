from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_summary import DataSetSummary, DataSetSummaryDict


class ListDataSetsResponse(SdkBaseModel):
    data_sets: list[DataSetSummary] = Field(alias="dataSets")
    """The list of data sets, containing information including the creation time, the data set name, the data set
    organization, the data set format, and the last time the data set was referenced or updated."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListDataSetsResponseDict(TypedDict):
    data_sets: list[DataSetSummaryDict]
    next_token: NotRequired[str]
