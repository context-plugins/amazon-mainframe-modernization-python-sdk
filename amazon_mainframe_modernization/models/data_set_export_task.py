from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_export_summary import DataSetExportSummary, DataSetExportSummaryDict


class DataSetExportTask(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The identifier of the data set export task."""

    status: str
    """The status of the data set export task."""

    summary: DataSetExportSummary
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """If dataset exports failed, the failure reason will show here."""


class DataSetExportTaskDict(TypedDict):
    task_id: str
    status: str
    summary: DataSetExportSummaryDict
    status_reason: NotRequired[str]
