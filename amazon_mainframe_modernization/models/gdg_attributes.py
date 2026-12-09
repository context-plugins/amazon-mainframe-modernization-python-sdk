from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GdgAttributes(SdkBaseModel):
    limit: Optional[int] = UNSET
    """The maximum number of generation data sets, up to 255, in a GDG."""

    roll_disposition: Optional[str] = Field(default=UNSET, alias="rollDisposition")
    """The disposition of the data set in the catalog."""


class GdgAttributesDict(TypedDict):
    limit: NotRequired[int]
    roll_disposition: NotRequired[str]
