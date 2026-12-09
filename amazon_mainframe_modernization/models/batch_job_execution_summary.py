from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .batch_job_identifier import BatchJobIdentifier, BatchJobIdentifierDict


class BatchJobExecutionSummary(SdkBaseModel):
    execution_id: str = Field(alias="executionId")
    """The unique identifier of this execution of the batch job."""

    application_id: str = Field(alias="applicationId")
    """The unique identifier of the application that hosts this batch job."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier of a particular batch job."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The name of a particular batch job."""

    job_type: Optional[str] = Field(default=UNSET, alias="jobType")
    """The type of a particular batch job execution."""

    status: str
    """The status of a particular batch job execution."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The timestamp when a particular batch job execution started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The timestamp when this batch job execution ended."""

    return_code: Optional[str] = Field(default=UNSET, alias="returnCode")
    """The batch job return code from either the Blu Age or Micro Focus runtime engines. For more information, see Batch
    return codes in the IBM WebSphere Application Server documentation."""

    batch_job_identifier: Optional[BatchJobIdentifier] = Field(default=UNSET, alias="batchJobIdentifier")
    """Exactly one member is set."""


class BatchJobExecutionSummaryDict(TypedDict):
    execution_id: str
    application_id: str
    job_id: NotRequired[str]
    job_name: NotRequired[str]
    job_type: NotRequired[str]
    status: str
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    return_code: NotRequired[str]
    batch_job_identifier: NotRequired[BatchJobIdentifierDict]
