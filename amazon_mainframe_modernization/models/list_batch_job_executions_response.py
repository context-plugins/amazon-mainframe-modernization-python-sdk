from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_job_execution_summary import BatchJobExecutionSummary, BatchJobExecutionSummaryDict


class ListBatchJobExecutionsResponse(SdkBaseModel):
    batch_job_executions: list[BatchJobExecutionSummary] = Field(alias="batchJobExecutions")
    """Returns a list of batch job executions for an application."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's returned when the response doesn't contain all batch job executions."""


class ListBatchJobExecutionsResponseDict(TypedDict):
    batch_job_executions: list[BatchJobExecutionSummaryDict]
    next_token: NotRequired[str]
