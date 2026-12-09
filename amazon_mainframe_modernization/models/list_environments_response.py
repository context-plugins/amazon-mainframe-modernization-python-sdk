from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_summary import EnvironmentSummary, EnvironmentSummaryDict


class ListEnvironmentsResponse(SdkBaseModel):
    environments: list[EnvironmentSummary]
    """Returns a list of summary details for all the runtime environments in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's returned when the response doesn't contain all the runtime environments."""


class ListEnvironmentsResponseDict(TypedDict):
    environments: list[EnvironmentSummaryDict]
    next_token: NotRequired[str]
