from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_import_summary import DataSetImportSummary, DataSetImportSummaryDict


class DataSetImportTask(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The identifier of the data set import task."""

    status: str
    """The status of the data set import task."""

    summary: DataSetImportSummary
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """If dataset import failed, the failure reason will show here."""


class DataSetImportTaskDict(TypedDict):
    task_id: str
    status: str
    summary: DataSetImportSummaryDict
    status_reason: NotRequired[str]
