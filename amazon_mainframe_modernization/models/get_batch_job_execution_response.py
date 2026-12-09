from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .batch_job_identifier import BatchJobIdentifier, BatchJobIdentifierDict
from .job_step_restart_marker import JobStepRestartMarker, JobStepRestartMarkerDict


class GetBatchJobExecutionResponse(SdkBaseModel):
    execution_id: str = Field(alias="executionId")
    """The unique identifier for this batch job execution."""

    application_id: str = Field(alias="applicationId")
    """The identifier of the application."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier for this batch job."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The name of this batch job."""

    job_user: Optional[str] = Field(default=UNSET, alias="jobUser")
    """The user for the job."""

    job_type: Optional[str] = Field(default=UNSET, alias="jobType")
    """The type of job."""

    status: str
    """The status of the batch job execution."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The timestamp when the batch job execution started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The timestamp when the batch job execution ended."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""

    return_code: Optional[str] = Field(default=UNSET, alias="returnCode")
    """The batch job return code from either the Blu Age or Micro Focus runtime engines. For more information, see Batch
    return codes in the IBM WebSphere Application Server documentation."""

    batch_job_identifier: Optional[BatchJobIdentifier] = Field(default=UNSET, alias="batchJobIdentifier")
    """Exactly one member is set."""

    job_step_restart_marker: Optional[JobStepRestartMarker] = Field(default=UNSET, alias="jobStepRestartMarker")


class GetBatchJobExecutionResponseDict(TypedDict):
    execution_id: str
    application_id: str
    job_id: NotRequired[str]
    job_name: NotRequired[str]
    job_user: NotRequired[str]
    job_type: NotRequired[str]
    status: str
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    status_reason: NotRequired[str]
    return_code: NotRequired[str]
    batch_job_identifier: NotRequired[BatchJobIdentifierDict]
    job_step_restart_marker: NotRequired[JobStepRestartMarkerDict]
