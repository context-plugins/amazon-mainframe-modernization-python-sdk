from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_import_task import DataSetImportTask, DataSetImportTaskDict


class ListDataSetImportHistoryResponse(SdkBaseModel):
    data_set_import_tasks: list[DataSetImportTask] = Field(alias="dataSetImportTasks")
    """The data set import tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListDataSetImportHistoryResponseDict(TypedDict):
    data_set_import_tasks: list[DataSetImportTaskDict]
    next_token: NotRequired[str]
