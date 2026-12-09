from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    message: str
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the missing resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of the missing resource."""


class ResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
