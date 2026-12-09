from __future__ import annotations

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
from ..errors.create_data_set_export_task_error import (
    CreateDataSetExportTaskErrorBody,
    create_data_set_export_task_error_mapper,
)
from ..errors.get_data_set_export_task_error import GetDataSetExportTaskErrorBody, get_data_set_export_task_error_mapper
from ..errors.list_batch_job_restart_points_error import (
    ListBatchJobRestartPointsErrorBody,
    list_batch_job_restart_points_error_mapper,
)
from ..errors.list_data_set_export_history_error import (
    ListDataSetExportHistoryErrorBody,
    list_data_set_export_history_error_mapper,
)
from ..models.applications_dataset_export_task_request import (
    ApplicationsDatasetExportTaskRequest,
    ApplicationsDatasetExportTaskRequestDict,
)
from ..models.create_data_set_export_task_response import CreateDataSetExportTaskResponse
from ..models.get_data_set_export_task_response import GetDataSetExportTaskResponse
from ..models.list_batch_job_restart_points_response import ListBatchJobRestartPointsResponse
from ..models.list_data_set_export_history_response import ListDataSetExportHistoryResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_data_set_export_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataSetExportTaskResponse:
        """Starts a data set export task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to export data sets.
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
            self._with_raw_response.create_data_set_export_task(
                application_id, body=body, request_options=request_options
            ),
        )

    def get_data_set_export_task(
        self, application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSetExportTaskResponse:
        """Gets the status of a data set import task initiated with the CreateDataSetExportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetExportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_set_export_task(application_id, task_id, request_options=request_options)
        )

    def list_batch_job_restart_points(
        self,
        application_id: str,
        execution_id: str,
        *,
        auth_secrets_manager_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBatchJobRestartPointsResponse:
        """Lists all the job steps for a JCL file to restart a batch job. This is only applicable for Micro Focus engine
        with versions 8.0.6 and above.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            auth_secrets_manager_arn: The Amazon Web Services Secrets Manager containing user's credentials for
                authentication and authorization for List Batch Job Restart Points operation.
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
            self._with_raw_response.list_batch_job_restart_points(
                application_id,
                execution_id,
                auth_secrets_manager_arn=auth_secrets_manager_arn,
                request_options=request_options,
            ),
        )

    def list_data_set_export_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSetExportHistoryResponse:
        """Lists the data set exports for the specified application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_set_export_history(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_data_set_export_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataSetExportTaskResponse:
        """Starts a data set export task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to export data sets.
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
            await self._with_raw_response.create_data_set_export_task(
                application_id, body=body, request_options=request_options
            ),
        )

    async def get_data_set_export_task(
        self, application_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSetExportTaskResponse:
        """Gets the status of a data set import task initiated with the CreateDataSetExportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetExportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_set_export_task(
                application_id, task_id, request_options=request_options
            ),
        )

    async def list_batch_job_restart_points(
        self,
        application_id: str,
        execution_id: str,
        *,
        auth_secrets_manager_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBatchJobRestartPointsResponse:
        """Lists all the job steps for a JCL file to restart a batch job. This is only applicable for Micro Focus engine
        with versions 8.0.6 and above.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            auth_secrets_manager_arn: The Amazon Web Services Secrets Manager containing user's credentials for
                authentication and authorization for List Batch Job Restart Points operation.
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
            await self._with_raw_response.list_batch_job_restart_points(
                application_id,
                execution_id,
                auth_secrets_manager_arn=auth_secrets_manager_arn,
                request_options=request_options,
            ),
        )

    async def list_data_set_export_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSetExportHistoryResponse:
        """Lists the data set exports for the specified application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_set_export_history(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_set_export_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetExportTaskResponse, CreateDataSetExportTaskErrorBody]:
        """Starts a data set export task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to export data sets.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-task"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataSetExportTaskResponse],
            error_mapper=create_data_set_export_task_error_mapper,
            request_options=request_options,
        )

    def get_data_set_export_task(
        self, application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetExportTaskResponse, GetDataSetExportTaskErrorBody]:
        """Gets the status of a data set import task initiated with the CreateDataSetExportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetExportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-tasks/{taskId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSetExportTaskResponse],
            error_mapper=get_data_set_export_task_error_mapper,
            request_options=request_options,
        )

    def list_batch_job_restart_points(
        self,
        application_id: str,
        execution_id: str,
        *,
        auth_secrets_manager_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobRestartPointsResponse, ListBatchJobRestartPointsErrorBody]:
        """Lists all the job steps for a JCL file to restart a batch job. This is only applicable for Micro Focus engine
        with versions 8.0.6 and above.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            auth_secrets_manager_arn: The Amazon Web Services Secrets Manager containing user's credentials for
                authentication and authorization for List Batch Job Restart Points operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions/{executionId}/steps"),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            query_params=[param[str | None]("authSecretsManagerArn", auth_secrets_manager_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBatchJobRestartPointsResponse],
            error_mapper=list_batch_job_restart_points_error_mapper,
            request_options=request_options,
        )

    def list_data_set_export_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetExportHistoryResponse, ListDataSetExportHistoryErrorBody]:
        """Lists the data set exports for the specified application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-tasks"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSetExportHistoryResponse],
            error_mapper=list_data_set_export_history_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_set_export_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetExportTaskResponse, CreateDataSetExportTaskErrorBody]:
        """Starts a data set export task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to export data sets.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-task"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataSetExportTaskResponse],
            error_mapper=create_data_set_export_task_error_mapper,
            request_options=request_options,
        )

    async def get_data_set_export_task(
        self, application_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetExportTaskResponse, GetDataSetExportTaskErrorBody]:
        """Gets the status of a data set import task initiated with the CreateDataSetExportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetExportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-tasks/{taskId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSetExportTaskResponse],
            error_mapper=get_data_set_export_task_error_mapper,
            request_options=request_options,
        )

    async def list_batch_job_restart_points(
        self,
        application_id: str,
        execution_id: str,
        *,
        auth_secrets_manager_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobRestartPointsResponse, ListBatchJobRestartPointsErrorBody]:
        """Lists all the job steps for a JCL file to restart a batch job. This is only applicable for Micro Focus engine
        with versions 8.0.6 and above.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            auth_secrets_manager_arn: The Amazon Web Services Secrets Manager containing user's credentials for
                authentication and authorization for List Batch Job Restart Points operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions/{executionId}/steps"),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            query_params=[param[str | None]("authSecretsManagerArn", auth_secrets_manager_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBatchJobRestartPointsResponse],
            error_mapper=list_batch_job_restart_points_error_mapper,
            request_options=request_options,
        )

    async def list_data_set_export_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetExportHistoryResponse, ListDataSetExportHistoryErrorBody]:
        """Lists the data set exports for the specified application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-export-tasks"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSetExportHistoryResponse],
            error_mapper=list_data_set_export_history_error_mapper,
            request_options=request_options,
        )
