from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentsRequestUpdateEnvironment(SdkBaseModel):
    desired_capacity: Optional[int] = Field(default=UNSET, alias="desiredCapacity")
    """The desired capacity for the runtime environment to update. The minimum possible value is 0 and the maximum is
    100."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type for the runtime environment to update."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The version of the runtime engine for the runtime environment."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """Configures the maintenance window that you want for the runtime environment. The maintenance window must have the
    format ddd:hh24:mi-ddd:hh24:mi and must be less than 24 hours. The following two examples are valid maintenance
    windows: sun:23:45-mon:00:15 or sat:01:00-sat:03:00. If you do not provide a value, a random system-generated value
    will be assigned."""

    apply_during_maintenance_window: Optional[bool] = Field(default=UNSET, alias="applyDuringMaintenanceWindow")
    """Indicates whether to update the runtime environment during the maintenance window. The default is false.
    Currently, Amazon Web Services Mainframe Modernization accepts the engineVersion parameter only if
    applyDuringMaintenanceWindow is true. If any parameter other than engineVersion is provided in
    UpdateEnvironmentRequest, it will fail if applyDuringMaintenanceWindow is set to true."""

    force_update: Optional[bool] = Field(default=UNSET, alias="forceUpdate")
    """Forces the updates on the environment. This option is needed if the applications in the environment are not
    stopped or if there are ongoing application-related activities in the environment. If you use this option, be aware
    that it could lead to data corruption in the applications, and that you might need to perform repair and recovery
    procedures for the applications. This option is not needed if the attribute being updated is
    preferredMaintenanceWindow."""


class EnvironmentsRequestUpdateEnvironmentDict(TypedDict):
    desired_capacity: NotRequired[int]
    instance_type: NotRequired[str]
    engine_version: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    apply_during_maintenance_window: NotRequired[bool]
    force_update: NotRequired[bool]
