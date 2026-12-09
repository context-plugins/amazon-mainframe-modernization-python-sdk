from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .maintenance_schedule import MaintenanceSchedule, MaintenanceScheduleDict


class PendingMaintenance(SdkBaseModel):
    schedule: Optional[MaintenanceSchedule] = UNSET
    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The specific runtime engine that the maintenance schedule applies to."""


class PendingMaintenanceDict(TypedDict):
    schedule: NotRequired[MaintenanceScheduleDict]
    engine_version: NotRequired[str]
