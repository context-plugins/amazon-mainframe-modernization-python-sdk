from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_import_item import DataSetImportItem, DataSetImportItemDict


class DataSetImportConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_location: Optional[str] = Field(default=UNSET, alias="s3Location")
    """The Amazon S3 location of the data sets."""

    data_sets: Optional[list[DataSetImportItem]] = Field(default=UNSET, alias="dataSets")
    """The data sets."""


class DataSetImportConfigDict(TypedDict):
    s3_location: NotRequired[str]
    data_sets: NotRequired[list[DataSetImportItemDict]]
