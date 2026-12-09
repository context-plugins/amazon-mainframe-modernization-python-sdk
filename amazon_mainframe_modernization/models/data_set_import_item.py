from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_set import DataSet, DataSetDict
from .external_location import ExternalLocation, ExternalLocationDict


class DataSetImportItem(SdkBaseModel):
    data_set: DataSet = Field(alias="dataSet")
    external_location: ExternalLocation = Field(alias="externalLocation")
    """Exactly one member is set."""


class DataSetImportItemDict(TypedDict):
    data_set: DataSetDict
    external_location: ExternalLocationDict
