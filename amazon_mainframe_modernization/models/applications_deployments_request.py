from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationsDeploymentsRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The identifier of the runtime environment where you want to deploy this application."""

    application_version: int = Field(alias="applicationVersion")
    """The version of the application to deploy."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request to create a deployment.
    The service generates the clientToken when the API call is triggered. The token expires after one hour, so if you
    retry the API within this timeframe with the same clientToken, you will get the same response. The service also
    handles deleting the clientToken after it expires."""


class ApplicationsDeploymentsRequestDict(TypedDict):
    environment_id: str
    application_version: int
    client_token: NotRequired[str]
