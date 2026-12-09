from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartBatchJobResponse(SdkBaseModel):
    execution_id: str = Field(alias="executionId")
    """The unique identifier of this execution of the batch job."""


class StartBatchJobResponseDict(TypedDict):
    execution_id: str
