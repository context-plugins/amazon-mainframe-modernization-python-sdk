from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    unwrap,
)
from ..errors.get_signed_bluinsights_url_error import (
    GetSignedBluinsightsUrlErrorBody,
    get_signed_bluinsights_url_error_mapper,
)
from ..models.get_signed_bluinsights_url_response import GetSignedBluinsightsUrlResponse
from ..server.server import Server


class SignedBiUrl:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SignedBiUrlWithRawResponse(client, server, auth)

    def get_signed_bluinsights_url(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSignedBluinsightsUrlResponse:
        """Gets a single sign-on URL that can be used to connect to AWS Blu Insights.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_signed_bluinsights_url(request_options=request_options))

    @property
    def with_raw_response(self) -> SignedBiUrlWithRawResponse:
        return self._with_raw_response


class AsyncSignedBiUrl:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSignedBiUrlWithRawResponse(client, server, auth)

    async def get_signed_bluinsights_url(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSignedBluinsightsUrlResponse:
        """Gets a single sign-on URL that can be used to connect to AWS Blu Insights.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_signed_bluinsights_url(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSignedBiUrlWithRawResponse:
        return self._with_raw_response


class SignedBiUrlWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_signed_bluinsights_url(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSignedBluinsightsUrlResponse, GetSignedBluinsightsUrlErrorBody]:
        """Gets a single sign-on URL that can be used to connect to AWS Blu Insights.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/signed-bi-url"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSignedBluinsightsUrlResponse],
            error_mapper=get_signed_bluinsights_url_error_mapper,
            request_options=request_options,
        )


class AsyncSignedBiUrlWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_signed_bluinsights_url(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSignedBluinsightsUrlResponse, GetSignedBluinsightsUrlErrorBody]:
        """Gets a single sign-on URL that can be used to connect to AWS Blu Insights.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/signed-bi-url"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSignedBluinsightsUrlResponse],
            error_mapper=get_signed_bluinsights_url_error_mapper,
            request_options=request_options,
        )
