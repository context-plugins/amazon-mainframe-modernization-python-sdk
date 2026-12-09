from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_batch_job_definition import FileBatchJobDefinition, FileBatchJobDefinitionDict
from .script_batch_job_definition import ScriptBatchJobDefinition, ScriptBatchJobDefinitionDict


class BatchJobDefinition(SdkBaseModel):
    """Exactly one member is set."""

    file_batch_job_definition: Optional[FileBatchJobDefinition] = Field(default=UNSET, alias="fileBatchJobDefinition")
    script_batch_job_definition: Optional[ScriptBatchJobDefinition] = Field(
        default=UNSET, alias="scriptBatchJobDefinition"
    )


class BatchJobDefinitionDict(TypedDict):
    file_batch_job_definition: NotRequired[FileBatchJobDefinitionDict]
    script_batch_job_definition: NotRequired[ScriptBatchJobDefinitionDict]
