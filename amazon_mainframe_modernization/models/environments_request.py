from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .high_availability_config import HighAvailabilityConfig, HighAvailabilityConfigDict
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class EnvironmentsRequest(SdkBaseModel):
    name: str
    """The name of the runtime environment. Must be unique within the account."""

    instance_type: str = Field(alias="instanceType")
    """The type of instance for the runtime environment."""

    description: Optional[str] = UNSET
    """The description of the runtime environment."""

    engine_type: str = Field(alias="engineType")
    """The engine type for the runtime environment."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The version of the engine type for the runtime environment."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The list of subnets associated with the VPC for this runtime environment."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The list of security groups for the VPC associated with this runtime environment."""

    storage_configurations: Optional[list[StorageConfiguration]] = Field(default=UNSET, alias="storageConfigurations")
    """Optional. The storage configurations for this runtime environment."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="publiclyAccessible")
    """Specifies whether the runtime environment is publicly accessible."""

    high_availability_config: Optional[HighAvailabilityConfig] = Field(default=UNSET, alias="highAvailabilityConfig")
    tags: Optional[dict[str, str]] = UNSET
    """The tags for the runtime environment."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """Configures the maintenance window that you want for the runtime environment. The maintenance window must have the
    format ddd:hh24:mi-ddd:hh24:mi and must be less than 24 hours. The following two examples are valid maintenance
    windows: sun:23:45-mon:00:15 or sat:01:00-sat:03:00. If you do not provide a value, a random system-generated value
    will be assigned."""

    network_type: Optional[str] = Field(default=UNSET, alias="networkType")
    """The network type required for the runtime environment."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request to create an environment.
    The service generates the clientToken when the API call is triggered. The token expires after one hour, so if you
    retry the API within this timeframe with the same clientToken, you will get the same response. The service also
    handles deleting the clientToken after it expires."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of a customer managed key."""


class EnvironmentsRequestDict(TypedDict):
    name: str
    instance_type: str
    description: NotRequired[str]
    engine_type: str
    engine_version: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    storage_configurations: NotRequired[list[StorageConfigurationDict]]
    publicly_accessible: NotRequired[bool]
    high_availability_config: NotRequired[HighAvailabilityConfigDict]
    tags: NotRequired[dict[str, str]]
    preferred_maintenance_window: NotRequired[str]
    network_type: NotRequired[str]
    client_token: NotRequired[str]
    kms_key_id: NotRequired[str]
