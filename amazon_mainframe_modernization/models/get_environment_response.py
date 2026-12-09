from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .high_availability_config import HighAvailabilityConfig, HighAvailabilityConfigDict
from .pending_maintenance import PendingMaintenance, PendingMaintenanceDict
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class GetEnvironmentResponse(SdkBaseModel):
    name: str
    """The name of the runtime environment. Must be unique within the account."""

    description: Optional[str] = UNSET
    """The description of the runtime environment."""

    environment_arn: str = Field(alias="environmentArn")
    """The Amazon Resource Name (ARN) of the runtime environment."""

    environment_id: str = Field(alias="environmentId")
    """The unique identifier of the runtime environment."""

    instance_type: str = Field(alias="instanceType")
    """The type of instance underlying the runtime environment."""

    status: str
    """The status of the runtime environment. If the Amazon Web Services Mainframe Modernization environment is missing
    a connection to the customer owned dependent resource, the status will be Unhealthy."""

    engine_type: str = Field(alias="engineType")
    """The target platform for the runtime environment."""

    engine_version: str = Field(alias="engineVersion")
    """The version of the runtime engine."""

    vpc_id: str = Field(alias="vpcId")
    """The unique identifier for the VPC used with this runtime environment."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The unique identifiers of the subnets assigned to this runtime environment."""

    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """The unique identifiers of the security groups assigned to this runtime environment."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the runtime environment was created."""

    storage_configurations: Optional[list[StorageConfiguration]] = Field(default=UNSET, alias="storageConfigurations")
    """The storage configurations defined for the runtime environment."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags defined for this runtime environment."""

    high_availability_config: Optional[HighAvailabilityConfig] = Field(default=UNSET, alias="highAvailabilityConfig")
    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="publiclyAccessible")
    """Whether applications running in this runtime environment are publicly accessible."""

    actual_capacity: Optional[int] = Field(default=UNSET, alias="actualCapacity")
    """The number of instances included in the runtime environment. A standalone runtime environment has a maximum of
    one instance. Currently, a high availability runtime environment has a maximum of two instances."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="loadBalancerArn")
    """The Amazon Resource Name (ARN) for the load balancer used with the runtime environment."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """The maintenance window for the runtime environment. If you don't provide a value for the maintenance window, the
    service assigns a random value."""

    pending_maintenance: Optional[PendingMaintenance] = Field(default=UNSET, alias="pendingMaintenance")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of a customer managed key."""

    network_type: Optional[str] = Field(default=UNSET, alias="networkType")
    """The network type supported by the runtime environment."""


class GetEnvironmentResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    environment_arn: str
    environment_id: str
    instance_type: str
    status: str
    engine_type: str
    engine_version: str
    vpc_id: str
    subnet_ids: list[str]
    security_group_ids: list[str]
    creation_time: RFC3339DateTime
    storage_configurations: NotRequired[list[StorageConfigurationDict]]
    tags: NotRequired[dict[str, str]]
    high_availability_config: NotRequired[HighAvailabilityConfigDict]
    publicly_accessible: NotRequired[bool]
    actual_capacity: NotRequired[int]
    load_balancer_arn: NotRequired[str]
    status_reason: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    pending_maintenance: NotRequired[PendingMaintenanceDict]
    kms_key_id: NotRequired[str]
    network_type: NotRequired[str]
