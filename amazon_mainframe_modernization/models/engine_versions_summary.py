from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EngineVersionsSummary(SdkBaseModel):
    engine_type: str = Field(alias="engineType")
    """The type of target platform for the application."""

    engine_version: str = Field(alias="engineVersion")
    """The version of the engine type used by the application."""


class EngineVersionsSummaryDict(TypedDict):
    engine_type: str
    engine_version: str
