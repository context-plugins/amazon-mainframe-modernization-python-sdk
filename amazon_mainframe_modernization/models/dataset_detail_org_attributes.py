from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gdg_detail_attributes import GdgDetailAttributes, GdgDetailAttributesDict
from .po_detail_attributes import PoDetailAttributes, PoDetailAttributesDict
from .ps_detail_attributes import PsDetailAttributes, PsDetailAttributesDict
from .vsam_detail_attributes import VsamDetailAttributes, VsamDetailAttributesDict


class DatasetDetailOrgAttributes(SdkBaseModel):
    """Exactly one member is set."""

    vsam: Optional[VsamDetailAttributes] = UNSET
    gdg: Optional[GdgDetailAttributes] = UNSET
    po: Optional[PoDetailAttributes] = UNSET
    ps: Optional[PsDetailAttributes] = UNSET


class DatasetDetailOrgAttributesDict(TypedDict):
    vsam: NotRequired[VsamDetailAttributesDict]
    gdg: NotRequired[GdgDetailAttributesDict]
    po: NotRequired[PoDetailAttributesDict]
    ps: NotRequired[PsDetailAttributesDict]
