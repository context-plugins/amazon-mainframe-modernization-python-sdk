from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_summary import ApplicationSummary, ApplicationSummaryDict


class ListApplicationsResponse(SdkBaseModel):
    applications: list[ApplicationSummary]
    """Returns a list of summary details for all the applications in a runtime environment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's returned when the response doesn't contain all applications."""


class ListApplicationsResponseDict(TypedDict):
    applications: list[ApplicationSummaryDict]
    next_token: NotRequired[str]
