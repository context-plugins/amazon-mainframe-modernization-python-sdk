from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_export_item import DataSetExportItem, DataSetExportItemDict


class DataSetExportConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_location: Optional[str] = Field(default=UNSET, alias="s3Location")
    """The Amazon S3 location of the data sets."""

    data_sets: Optional[list[DataSetExportItem]] = Field(default=UNSET, alias="dataSets")
    """The data sets."""


class DataSetExportConfigDict(TypedDict):
    s3_location: NotRequired[str]
    data_sets: NotRequired[list[DataSetExportItemDict]]
