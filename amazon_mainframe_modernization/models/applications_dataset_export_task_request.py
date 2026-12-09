from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_export_config import DataSetExportConfig, DataSetExportConfigDict


class ApplicationsDatasetExportTaskRequest(SdkBaseModel):
    export_config: DataSetExportConfig = Field(alias="exportConfig")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request to create a data set
    export. The service generates the clientToken when the API call is triggered. The token expires after one hour, so
    if you retry the API within this timeframe with the same clientToken, you will get the same response. The service
    also handles deleting the clientToken after it expires."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of a customer managed key."""


class ApplicationsDatasetExportTaskRequestDict(TypedDict):
    export_config: DataSetExportConfigDict
    client_token: NotRequired[str]
    kms_key_id: NotRequired[str]
