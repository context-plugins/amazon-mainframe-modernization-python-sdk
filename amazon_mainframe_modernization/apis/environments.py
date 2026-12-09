from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_environment_error import CreateEnvironmentErrorBody, create_environment_error_mapper
from ..errors.delete_application_from_environment2_error import (
    DeleteApplicationFromEnvironment2ErrorBody,
    delete_application_from_environment2_error_mapper,
)
from ..errors.delete_environment_error import DeleteEnvironmentErrorBody, delete_environment_error_mapper
from ..errors.get_environment_error import GetEnvironmentErrorBody, get_environment_error_mapper
from ..errors.list_environments_error import ListEnvironmentsErrorBody, list_environments_error_mapper
from ..errors.update_environment_error import UpdateEnvironmentErrorBody, update_environment_error_mapper
from ..models.create_environment_response import CreateEnvironmentResponse
from ..models.environments_request import EnvironmentsRequest, EnvironmentsRequestDict
from ..models.environments_request_update_environment import (
    EnvironmentsRequestUpdateEnvironment,
    EnvironmentsRequestUpdateEnvironmentDict,
)
from ..models.get_environment_response import GetEnvironmentResponse
from ..models.list_environments_response import ListEnvironmentsResponse
from ..models.update_environment_response import UpdateEnvironmentResponse
from ..server.server import Server


class Environments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentsWithRawResponse(client, server, auth)

    def create_environment(
        self,
        *,
        body: EnvironmentsRequest | EnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentResponse:
        """Creates a runtime environment for a given runtime engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_environment(body=body, request_options=request_options))

    def delete_application_from_environment2(
        self, application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific application from the specific runtime environment where it was previously deployed. You
        cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it.
        This API removes the association of the application with the runtime environment so you can delete the
        environment smoothly.

        Args:
            application_id: The unique identifier of the application you want to delete.
            environment_id: The unique identifier of the runtime environment where the application was previously
                deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_application_from_environment2(
                application_id, environment_id, request_options=request_options
            ),
        )

    def delete_environment(
        self, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific runtime environment. The environment cannot contain deployed applications. If it does, you
        must delete those applications before you delete the environment.

        Args:
            environment_id: The unique identifier of the runtime environment you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_environment(environment_id, request_options=request_options))

    def get_environment(
        self, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEnvironmentResponse:
        """Describes a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_environment(environment_id, request_options=request_options))

    def list_environments(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        engine_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEnvironmentsResponse:
        """Lists the runtime environments.

        Args:
            next_token: A pagination token to control the number of runtime environments displayed in the list.
            max_results: The maximum number of runtime environments to return.
            names: The names of the runtime environments. Must be unique within the account.
            engine_type: The engine type for the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_environments(
                next_token=next_token,
                max_results=max_results,
                names=names,
                engine_type=engine_type,
                request_options=request_options,
            ),
        )

    def update_environment(
        self,
        environment_id: str,
        *,
        body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentResponse:
        """Updates the configuration details for a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_environment(environment_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EnvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentsWithRawResponse(client, server, auth)

    async def create_environment(
        self,
        *,
        body: EnvironmentsRequest | EnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEnvironmentResponse:
        """Creates a runtime environment for a given runtime engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_environment(body=body, request_options=request_options))

    async def delete_application_from_environment2(
        self, application_id: str, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific application from the specific runtime environment where it was previously deployed. You
        cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it.
        This API removes the association of the application with the runtime environment so you can delete the
        environment smoothly.

        Args:
            application_id: The unique identifier of the application you want to delete.
            environment_id: The unique identifier of the runtime environment where the application was previously
                deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_application_from_environment2(
                application_id, environment_id, request_options=request_options
            ),
        )

    async def delete_environment(
        self, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific runtime environment. The environment cannot contain deployed applications. If it does, you
        must delete those applications before you delete the environment.

        Args:
            environment_id: The unique identifier of the runtime environment you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_environment(environment_id, request_options=request_options))

    async def get_environment(
        self, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEnvironmentResponse:
        """Describes a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_environment(environment_id, request_options=request_options))

    async def list_environments(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        engine_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEnvironmentsResponse:
        """Lists the runtime environments.

        Args:
            next_token: A pagination token to control the number of runtime environments displayed in the list.
            max_results: The maximum number of runtime environments to return.
            names: The names of the runtime environments. Must be unique within the account.
            engine_type: The engine type for the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_environments(
                next_token=next_token,
                max_results=max_results,
                names=names,
                engine_type=engine_type,
                request_options=request_options,
            ),
        )

    async def update_environment(
        self,
        environment_id: str,
        *,
        body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEnvironmentResponse:
        """Updates the configuration details for a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_environment(environment_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentsWithRawResponse:
        return self._with_raw_response


class EnvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment(
        self,
        *,
        body: EnvironmentsRequest | EnvironmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentResponse, CreateEnvironmentErrorBody]:
        """Creates a runtime environment for a given runtime engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/environments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnvironmentsRequest | EnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEnvironmentResponse],
            error_mapper=create_environment_error_mapper,
            request_options=request_options,
        )

    def delete_application_from_environment2(
        self, application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironment2ErrorBody]:
        """Deletes a specific application from the specific runtime environment where it was previously deployed. You
        cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it.
        This API removes the association of the application with the runtime environment so you can delete the
        environment smoothly.

        Args:
            application_id: The unique identifier of the application you want to delete.
            environment_id: The unique identifier of the runtime environment where the application was previously
                deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/environment/{environmentId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_from_environment2_error_mapper,
            request_options=request_options,
        )

    def delete_environment(
        self, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEnvironmentErrorBody]:
        """Deletes a specific runtime environment. The environment cannot contain deployed applications. If it does, you
        must delete those applications before you delete the environment.

        Args:
            environment_id: The unique identifier of the runtime environment you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    def get_environment(
        self, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentResponse, GetEnvironmentErrorBody]:
        """Describes a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEnvironmentResponse],
            error_mapper=get_environment_error_mapper,
            request_options=request_options,
        )

    def list_environments(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        engine_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentsResponse, ListEnvironmentsErrorBody]:
        """Lists the runtime environments.

        Args:
            next_token: A pagination token to control the number of runtime environments displayed in the list.
            max_results: The maximum number of runtime environments to return.
            names: The names of the runtime environments. Must be unique within the account.
            engine_type: The engine type for the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/environments"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("names", names),
                param[str | None]("engineType", engine_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEnvironmentsResponse],
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    def update_environment(
        self,
        environment_id: str,
        *,
        body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentResponse, UpdateEnvironmentErrorBody]:
        """Updates the configuration details for a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEnvironmentResponse],
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment(
        self,
        *,
        body: EnvironmentsRequest | EnvironmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEnvironmentResponse, CreateEnvironmentErrorBody]:
        """Creates a runtime environment for a given runtime engine.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/environments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnvironmentsRequest | EnvironmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEnvironmentResponse],
            error_mapper=create_environment_error_mapper,
            request_options=request_options,
        )

    async def delete_application_from_environment2(
        self, application_id: str, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironment2ErrorBody]:
        """Deletes a specific application from the specific runtime environment where it was previously deployed. You
        cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it.
        This API removes the association of the application with the runtime environment so you can delete the
        environment smoothly.

        Args:
            application_id: The unique identifier of the application you want to delete.
            environment_id: The unique identifier of the runtime environment where the application was previously
                deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/environment/{environmentId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_from_environment2_error_mapper,
            request_options=request_options,
        )

    async def delete_environment(
        self, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEnvironmentErrorBody]:
        """Deletes a specific runtime environment. The environment cannot contain deployed applications. If it does, you
        must delete those applications before you delete the environment.

        Args:
            environment_id: The unique identifier of the runtime environment you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    async def get_environment(
        self, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEnvironmentResponse, GetEnvironmentErrorBody]:
        """Describes a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEnvironmentResponse],
            error_mapper=get_environment_error_mapper,
            request_options=request_options,
        )

    async def list_environments(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        engine_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEnvironmentsResponse, ListEnvironmentsErrorBody]:
        """Lists the runtime environments.

        Args:
            next_token: A pagination token to control the number of runtime environments displayed in the list.
            max_results: The maximum number of runtime environments to return.
            names: The names of the runtime environments. Must be unique within the account.
            engine_type: The engine type for the runtime environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/environments"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("names", names),
                param[str | None]("engineType", engine_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEnvironmentsResponse],
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    async def update_environment(
        self,
        environment_id: str,
        *,
        body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEnvironmentResponse, UpdateEnvironmentErrorBody]:
        """Updates the configuration details for a specific runtime environment.

        Args:
            environment_id: The unique identifier of the runtime environment that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/environments/{environmentId}"),
            path_params=[param[str]("environmentId", environment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEnvironmentResponse],
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )
