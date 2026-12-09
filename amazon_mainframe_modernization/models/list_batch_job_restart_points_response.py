from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_step import JobStep, JobStepDict


class ListBatchJobRestartPointsResponse(SdkBaseModel):
    batch_job_steps: Optional[list[JobStep]] = Field(default=UNSET, alias="batchJobSteps")
    """Returns all the batch job steps and related information for a batch job that previously ran."""


class ListBatchJobRestartPointsResponseDict(TypedDict):
    batch_job_steps: NotRequired[list[JobStepDict]]
