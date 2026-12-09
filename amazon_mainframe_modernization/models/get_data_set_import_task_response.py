from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_import_summary import DataSetImportSummary, DataSetImportSummaryDict


class GetDataSetImportTaskResponse(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The task identifier."""

    status: str
    """The status of the task."""

    summary: Optional[DataSetImportSummary] = UNSET


class GetDataSetImportTaskResponseDict(TypedDict):
    task_id: str
    status: str
    summary: NotRequired[DataSetImportSummaryDict]
