from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationsBatchJobExecutionsCancelRequest(SdkBaseModel):
    auth_secrets_manager_arn: Optional[str] = Field(default=UNSET, alias="authSecretsManagerArn")
    """The Amazon Web Services Secrets Manager containing user's credentials for authentication and authorization for
    Cancel Batch Job Execution operation."""


class ApplicationsBatchJobExecutionsCancelRequestDict(TypedDict):
    auth_secrets_manager_arn: NotRequired[str]
