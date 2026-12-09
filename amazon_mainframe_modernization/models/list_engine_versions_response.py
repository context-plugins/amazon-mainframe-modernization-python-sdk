from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_versions_summary import EngineVersionsSummary, EngineVersionsSummaryDict


class ListEngineVersionsResponse(SdkBaseModel):
    engine_versions: list[EngineVersionsSummary] = Field(alias="engineVersions")
    """Returns the engine versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListEngineVersionsResponseDict(TypedDict):
    engine_versions: list[EngineVersionsSummaryDict]
    next_token: NotRequired[str]
