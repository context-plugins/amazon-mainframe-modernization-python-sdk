from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_export_summary import DataSetExportSummary, DataSetExportSummaryDict


class GetDataSetExportTaskResponse(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The task identifier."""

    status: str
    """The status of the task."""

    summary: Optional[DataSetExportSummary] = UNSET
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """If dataset export failed, the failure reason will show here."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The identifier of a customer managed key used for exported data set encryption."""


class GetDataSetExportTaskResponseDict(TypedDict):
    task_id: str
    status: str
    summary: NotRequired[DataSetExportSummaryDict]
    status_reason: NotRequired[str]
    kms_key_arn: NotRequired[str]
