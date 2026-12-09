from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MaintenanceSchedule(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time the scheduled maintenance is to start."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time the scheduled maintenance is to end."""


class MaintenanceScheduleDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
