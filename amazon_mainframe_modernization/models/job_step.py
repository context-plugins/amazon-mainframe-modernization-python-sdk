from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class JobStep(SdkBaseModel):
    step_number: Optional[int] = Field(default=UNSET, alias="stepNumber")
    """The number of a step."""

    step_name: Optional[str] = Field(default=UNSET, alias="stepName")
    """The name of a step."""

    proc_step_number: Optional[int] = Field(default=UNSET, alias="procStepNumber")
    """The number of a procedure step."""

    proc_step_name: Optional[str] = Field(default=UNSET, alias="procStepName")
    """The name of a procedure step."""

    step_cond_code: Optional[str] = Field(default=UNSET, alias="stepCondCode")
    """The condition code of a step."""

    step_restartable: Optional[bool] = Field(default=UNSET, alias="stepRestartable")
    """Specifies if a step can be restarted or not."""

    step_checkpoint: Optional[int] = Field(default=UNSET, alias="stepCheckpoint")
    """A registered step-level checkpoint identifier that can be used for restarting an Amazon Web Services Blu Age
    application batch job."""

    step_checkpoint_status: Optional[str] = Field(default=UNSET, alias="stepCheckpointStatus")
    """The step-level checkpoint status for an Amazon Web Services Blu Age application batch job."""

    step_checkpoint_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stepCheckpointTime")
    """The step-level checkpoint status for an Amazon Web Services Blu Age application batch job."""


class JobStepDict(TypedDict):
    step_number: NotRequired[int]
    step_name: NotRequired[str]
    proc_step_number: NotRequired[int]
    proc_step_name: NotRequired[str]
    step_cond_code: NotRequired[str]
    step_restartable: NotRequired[bool]
    step_checkpoint: NotRequired[int]
    step_checkpoint_status: NotRequired[str]
    step_checkpoint_time: NotRequired[RFC3339DateTime]
