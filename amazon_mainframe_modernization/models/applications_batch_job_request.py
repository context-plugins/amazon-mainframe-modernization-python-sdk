from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_job_identifier import BatchJobIdentifier, BatchJobIdentifierDict


class ApplicationsBatchJobRequest(SdkBaseModel):
    batch_job_identifier: BatchJobIdentifier = Field(alias="batchJobIdentifier")
    """Exactly one member is set."""

    job_params: Optional[dict[str, str]] = Field(default=UNSET, alias="jobParams")
    """The collection of batch job parameters. For details about limits for keys and values, see Coding variables in
    JCL."""

    auth_secrets_manager_arn: Optional[str] = Field(default=UNSET, alias="authSecretsManagerArn")
    """The Amazon Web Services Secrets Manager containing user's credentials for authentication and authorization for
    Start Batch Job execution operation."""


class ApplicationsBatchJobRequestDict(TypedDict):
    batch_job_identifier: BatchJobIdentifierDict
    job_params: NotRequired[dict[str, str]]
    auth_secrets_manager_arn: NotRequired[str]
