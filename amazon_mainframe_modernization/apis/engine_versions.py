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
    param,
    unwrap,
)
from ..errors.list_engine_versions_error import ListEngineVersionsErrorBody, list_engine_versions_error_mapper
from ..models.list_engine_versions_response import ListEngineVersionsResponse
from ..server.server import Server


class EngineVersions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EngineVersionsWithRawResponse(client, server, auth)

    def list_engine_versions(
        self,
        *,
        engine_type: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEngineVersionsResponse:
        """Lists the available engine versions.

        Args:
            engine_type: The type of target platform.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_engine_versions(
                engine_type=engine_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EngineVersionsWithRawResponse:
        return self._with_raw_response


class AsyncEngineVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEngineVersionsWithRawResponse(client, server, auth)

    async def list_engine_versions(
        self,
        *,
        engine_type: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEngineVersionsResponse:
        """Lists the available engine versions.

        Args:
            engine_type: The type of target platform.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_engine_versions(
                engine_type=engine_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEngineVersionsWithRawResponse:
        return self._with_raw_response


class EngineVersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_engine_versions(
        self,
        *,
        engine_type: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEngineVersionsResponse, ListEngineVersionsErrorBody]:
        """Lists the available engine versions.

        Args:
            engine_type: The type of target platform.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/engine-versions"),
            query_params=[
                param[str | None]("engineType", engine_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEngineVersionsResponse],
            error_mapper=list_engine_versions_error_mapper,
            request_options=request_options,
        )


class AsyncEngineVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_engine_versions(
        self,
        *,
        engine_type: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEngineVersionsResponse, ListEngineVersionsErrorBody]:
        """Lists the available engine versions.

        Args:
            engine_type: The type of target platform.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/engine-versions"),
            query_params=[
                param[str | None]("engineType", engine_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEngineVersionsResponse],
            error_mapper=list_engine_versions_error_mapper,
            request_options=request_options,
        )
