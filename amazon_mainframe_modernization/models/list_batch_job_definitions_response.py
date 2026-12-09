from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_job_definition import BatchJobDefinition, BatchJobDefinitionDict


class ListBatchJobDefinitionsResponse(SdkBaseModel):
    batch_job_definitions: list[BatchJobDefinition] = Field(alias="batchJobDefinitions")
    """The list of batch job definitions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more items to return, this contains a token that is passed to a subsequent call to this operation to
    retrieve the next set of items."""


class ListBatchJobDefinitionsResponseDict(TypedDict):
    batch_job_definitions: list[BatchJobDefinitionDict]
    next_token: NotRequired[str]
