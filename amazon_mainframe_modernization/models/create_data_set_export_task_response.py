from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDataSetExportTaskResponse(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The task identifier. This operation is asynchronous. Use this identifier with the GetDataSetExportTask operation
    to obtain the status of this task."""


class CreateDataSetExportTaskResponseDict(TypedDict):
    task_id: str
