from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .job_step_restart_marker import JobStepRestartMarker, JobStepRestartMarkerDict


class RestartBatchJobIdentifier(SdkBaseModel):
    execution_id: str = Field(alias="executionId")
    """The executionId from the StartBatchJob response when the job ran for the first time."""

    job_step_restart_marker: JobStepRestartMarker = Field(alias="jobStepRestartMarker")


class RestartBatchJobIdentifierDict(TypedDict):
    execution_id: str
    job_step_restart_marker: JobStepRestartMarkerDict
