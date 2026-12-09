from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .definition import Definition, DefinitionDict


class ApplicationsRequestUpdateApplication(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the application to update."""

    current_application_version: int = Field(alias="currentApplicationVersion")
    """The current version of the application to update."""

    definition: Optional[Definition] = UNSET
    """Exactly one member is set."""


class ApplicationsRequestUpdateApplicationDict(TypedDict):
    description: NotRequired[str]
    current_application_version: int
    definition: NotRequired[DefinitionDict]
