from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_batch_job_identifier import FileBatchJobIdentifier, FileBatchJobIdentifierDict
from .restart_batch_job_identifier import RestartBatchJobIdentifier, RestartBatchJobIdentifierDict
from .s3_batch_job_identifier import S3BatchJobIdentifier, S3BatchJobIdentifierDict
from .script_batch_job_identifier import ScriptBatchJobIdentifier, ScriptBatchJobIdentifierDict


class BatchJobIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    file_batch_job_identifier: Optional[FileBatchJobIdentifier] = Field(default=UNSET, alias="fileBatchJobIdentifier")
    script_batch_job_identifier: Optional[ScriptBatchJobIdentifier] = Field(
        default=UNSET, alias="scriptBatchJobIdentifier"
    )
    s3_batch_job_identifier: Optional[S3BatchJobIdentifier] = Field(default=UNSET, alias="s3BatchJobIdentifier")
    restart_batch_job_identifier: Optional[RestartBatchJobIdentifier] = Field(
        default=UNSET, alias="restartBatchJobIdentifier"
    )


class BatchJobIdentifierDict(TypedDict):
    file_batch_job_identifier: NotRequired[FileBatchJobIdentifierDict]
    script_batch_job_identifier: NotRequired[ScriptBatchJobIdentifierDict]
    s3_batch_job_identifier: NotRequired[S3BatchJobIdentifierDict]
    restart_batch_job_identifier: NotRequired[RestartBatchJobIdentifierDict]
