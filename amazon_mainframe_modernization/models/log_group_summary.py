from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LogGroupSummary(SdkBaseModel):
    log_type: str = Field(alias="logType")
    """The type of log."""

    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""


class LogGroupSummaryDict(TypedDict):
    log_type: str
    log_group_name: str
