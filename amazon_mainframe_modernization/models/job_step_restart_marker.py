from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobStepRestartMarker(SdkBaseModel):
    from_step: str = Field(alias="fromStep")
    """The step name that a batch job was restarted from."""

    from_proc_step: Optional[str] = Field(default=UNSET, alias="fromProcStep")
    """The procedure step name that a batch job was restarted from."""

    to_step: Optional[str] = Field(default=UNSET, alias="toStep")
    """The step name that a batch job was restarted to."""

    to_proc_step: Optional[str] = Field(default=UNSET, alias="toProcStep")
    """The procedure step name that a batch job was restarted to."""

    step_checkpoint: Optional[int] = Field(default=UNSET, alias="stepCheckpoint")
    """Skip selected step and issue a restart from immediate successor step for an Amazon Web Services Blu Age
    application batch job."""

    skip: Optional[bool] = UNSET
    """The step-level checkpoint timestamp (creation or last modification) for an Amazon Web Services Blu Age
    application batch job."""


class JobStepRestartMarkerDict(TypedDict):
    from_step: str
    from_proc_step: NotRequired[str]
    to_step: NotRequired[str]
    to_proc_step: NotRequired[str]
    step_checkpoint: NotRequired[int]
    skip: NotRequired[bool]
