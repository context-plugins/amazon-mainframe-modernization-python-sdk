from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSignedBluinsightsUrlResponse(SdkBaseModel):
    signed_bi_url: str = Field(alias="signedBiUrl")
    """Single sign-on AWS Blu Insights URL."""


class GetSignedBluinsightsUrlResponseDict(TypedDict):
    signed_bi_url: str
