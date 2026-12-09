from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_summary import DeploymentSummary, DeploymentSummaryDict


class ListDeploymentsResponse(SdkBaseModel):
    deployments: list[DeploymentSummary]
    """The list of deployments that is returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListDeploymentsResponseDict(TypedDict):
    deployments: list[DeploymentSummaryDict]
    next_token: NotRequired[str]
