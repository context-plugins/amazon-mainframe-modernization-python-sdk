from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: Optional[str] = UNSET
    """The reason why it failed service validation."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The list of fields that failed service validation."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[str]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
