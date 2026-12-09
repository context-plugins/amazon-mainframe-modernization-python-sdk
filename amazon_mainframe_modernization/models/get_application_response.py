from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application_version_summary import ApplicationVersionSummary, ApplicationVersionSummaryDict
from .deployed_version_summary import DeployedVersionSummary, DeployedVersionSummaryDict
from .log_group_summary import LogGroupSummary, LogGroupSummaryDict


class GetApplicationResponse(SdkBaseModel):
    name: str
    """The unique identifier of the application."""

    description: Optional[str] = UNSET
    """The description of the application."""

    application_id: str = Field(alias="applicationId")
    """The identifier of the application."""

    application_arn: str = Field(alias="applicationArn")
    """The Amazon Resource Name (ARN) of the application."""

    status: str
    """The status of the application."""

    latest_version: ApplicationVersionSummary = Field(alias="latestVersion")
    deployed_version: Optional[DeployedVersionSummary] = Field(default=UNSET, alias="deployedVersion")
    engine_type: str = Field(alias="engineType")
    """The type of the target platform for the application."""

    log_groups: Optional[list[LogGroupSummary]] = Field(default=UNSET, alias="logGroups")
    """The list of log summaries. Each log summary includes the log type as well as the log group identifier. These are
    CloudWatch logs. Amazon Web Services Mainframe Modernization pushes the application log to CloudWatch under the
    customer's account."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when this application was created."""

    last_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStartTime")
    """The timestamp when you last started the application. Null until the application runs for the first time."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of tags associated with the application."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The identifier of the runtime environment where you want to deploy the application."""

    target_group_arns: Optional[list[str]] = Field(default=UNSET, alias="targetGroupArns")
    """Returns the Amazon Resource Names (ARNs) of the target groups that are attached to the network load balancer."""

    listener_arns: Optional[list[str]] = Field(default=UNSET, alias="listenerArns")
    """The Amazon Resource Name (ARN) for the network load balancer listener created in your Amazon Web Services
    account. Amazon Web Services Mainframe Modernization creates this listener for you the first time you deploy an
    application."""

    listener_ports: Optional[list[int]] = Field(default=UNSET, alias="listenerPorts")
    """The port associated with the network load balancer listener created in your Amazon Web Services account."""

    load_balancer_dns_name: Optional[str] = Field(default=UNSET, alias="loadBalancerDnsName")
    """The public DNS name of the load balancer created in your Amazon Web Services account."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the reported status."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of a customer managed key."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the role associated with the application."""


class GetApplicationResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    application_id: str
    application_arn: str
    status: str
    latest_version: ApplicationVersionSummaryDict
    deployed_version: NotRequired[DeployedVersionSummaryDict]
    engine_type: str
    log_groups: NotRequired[list[LogGroupSummaryDict]]
    creation_time: RFC3339DateTime
    last_start_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    environment_id: NotRequired[str]
    target_group_arns: NotRequired[list[str]]
    listener_arns: NotRequired[list[str]]
    listener_ports: NotRequired[list[int]]
    load_balancer_dns_name: NotRequired[str]
    status_reason: NotRequired[str]
    kms_key_id: NotRequired[str]
    role_arn: NotRequired[str]
