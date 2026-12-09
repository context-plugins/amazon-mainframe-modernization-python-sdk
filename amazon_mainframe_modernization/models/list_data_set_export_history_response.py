from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_export_task import DataSetExportTask, DataSetExportTaskDict


class ListDataSetExportHistoryResponse(SdkBaseModel):
    data_set_export_tasks: list[DataSetExportTask] = Field(alias="dataSetExportTasks")
    """The data set export tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListDataSetExportHistoryResponseDict(TypedDict):
    data_set_export_tasks: list[DataSetExportTaskDict]
    next_token: NotRequired[str]
