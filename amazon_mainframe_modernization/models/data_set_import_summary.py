from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSetImportSummary(SdkBaseModel):
    total: int
    """The total number of data set imports."""

    succeeded: int
    """The number of data set imports that have succeeded."""

    failed: int
    """The number of data set imports that have failed."""

    pending: int
    """The number of data set imports that are pending."""

    in_progress: int = Field(alias="inProgress")
    """The number of data set imports that are in progress."""


class DataSetImportSummaryDict(TypedDict):
    total: int
    succeeded: int
    failed: int
    pending: int
    in_progress: int
