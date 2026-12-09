from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_set_import_config import DataSetImportConfig, DataSetImportConfigDict


class ApplicationsDatasetImportTaskRequest(SdkBaseModel):
    import_config: DataSetImportConfig = Field(alias="importConfig")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request to create a data set
    import. The service generates the clientToken when the API call is triggered. The token expires after one hour, so
    if you retry the API within this timeframe with the same clientToken, you will get the same response. The service
    also handles deleting the clientToken after it expires."""


class ApplicationsDatasetImportTaskRequestDict(TypedDict):
    import_config: DataSetImportConfigDict
    client_token: NotRequired[str]
