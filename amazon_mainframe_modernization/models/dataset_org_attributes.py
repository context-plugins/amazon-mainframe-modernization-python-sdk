from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gdg_attributes import GdgAttributes, GdgAttributesDict
from .po_attributes import PoAttributes, PoAttributesDict
from .ps_attributes import PsAttributes, PsAttributesDict
from .vsam_attributes import VsamAttributes, VsamAttributesDict


class DatasetOrgAttributes(SdkBaseModel):
    """Exactly one member is set."""

    vsam: Optional[VsamAttributes] = UNSET
    gdg: Optional[GdgAttributes] = UNSET
    po: Optional[PoAttributes] = UNSET
    ps: Optional[PsAttributes] = UNSET


class DatasetOrgAttributesDict(TypedDict):
    vsam: NotRequired[VsamAttributesDict]
    gdg: NotRequired[GdgAttributesDict]
    po: NotRequired[PoAttributesDict]
    ps: NotRequired[PsAttributesDict]
