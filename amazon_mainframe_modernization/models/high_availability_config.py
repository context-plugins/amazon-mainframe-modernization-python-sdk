from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HighAvailabilityConfig(SdkBaseModel):
    desired_capacity: int = Field(alias="desiredCapacity")
    """The number of instances in a high availability configuration. The minimum possible value is 1 and the maximum is
    100."""


class HighAvailabilityConfigDict(TypedDict):
    desired_capacity: int
