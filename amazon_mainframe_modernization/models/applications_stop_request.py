from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationsStopRequest(SdkBaseModel):
    force_stop: Optional[bool] = Field(default=UNSET, alias="forceStop")
    """Stopping an application process can take a long time. Setting this parameter to true lets you force stop the
    application so you don't need to wait until the process finishes to apply another action on the application. The
    default value is false."""


class ApplicationsStopRequestDict(TypedDict):
    force_stop: NotRequired[bool]
