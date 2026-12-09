from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_version_summary import ApplicationVersionSummary, ApplicationVersionSummaryDict


class ListApplicationVersionsResponse(SdkBaseModel):
    application_versions: list[ApplicationVersionSummary] = Field(alias="applicationVersions")
    """The list of application versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListApplicationVersionsResponseDict(TypedDict):
    application_versions: list[ApplicationVersionSummaryDict]
    next_token: NotRequired[str]
