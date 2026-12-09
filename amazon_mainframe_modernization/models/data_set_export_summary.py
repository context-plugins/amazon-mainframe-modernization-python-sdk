from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSetExportSummary(SdkBaseModel):
    total: int
    """The total number of data set exports."""

    succeeded: int
    """The number of data set exports that have succeeded."""

    failed: int
    """The number of data set exports that have failed."""

    pending: int
    """The number of data set exports that are pending."""

    in_progress: int = Field(alias="inProgress")
    """The number of data set exports that are in progress."""


class DataSetExportSummaryDict(TypedDict):
    total: int
    succeeded: int
    failed: int
    pending: int
    in_progress: int
