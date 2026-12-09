from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .external_location import ExternalLocation, ExternalLocationDict


class DataSetExportItem(SdkBaseModel):
    dataset_name: str = Field(alias="datasetName")
    """The data set."""

    external_location: ExternalLocation = Field(alias="externalLocation")
    """Exactly one member is set."""


class DataSetExportItemDict(TypedDict):
    dataset_name: str
    external_location: ExternalLocationDict
