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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_batch_job_execution_error import (
    CancelBatchJobExecutionErrorBody,
    cancel_batch_job_execution_error_mapper,
)
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.create_data_set_import_task_error import (
    CreateDataSetImportTaskErrorBody,
    create_data_set_import_task_error_mapper,
)
from ..errors.create_deployment_error import CreateDeploymentErrorBody, create_deployment_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.delete_application_from_environment_error import (
    DeleteApplicationFromEnvironmentErrorBody,
    delete_application_from_environment_error_mapper,
)
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.get_application_version_error import GetApplicationVersionErrorBody, get_application_version_error_mapper
from ..errors.get_batch_job_execution_error import GetBatchJobExecutionErrorBody, get_batch_job_execution_error_mapper
from ..errors.get_data_set_details_error import GetDataSetDetailsErrorBody, get_data_set_details_error_mapper
from ..errors.get_data_set_import_task_error import GetDataSetImportTaskErrorBody, get_data_set_import_task_error_mapper
from ..errors.get_deployment_error import GetDeploymentErrorBody, get_deployment_error_mapper
from ..errors.list_application_versions_error import (
    ListApplicationVersionsErrorBody,
    list_application_versions_error_mapper,
)
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.list_batch_job_definitions_error import (
    ListBatchJobDefinitionsErrorBody,
    list_batch_job_definitions_error_mapper,
)
from ..errors.list_batch_job_executions_error import (
    ListBatchJobExecutionsErrorBody,
    list_batch_job_executions_error_mapper,
)
from ..errors.list_data_set_import_history_error import (
    ListDataSetImportHistoryErrorBody,
    list_data_set_import_history_error_mapper,
)
from ..errors.list_data_sets_error import ListDataSetsErrorBody, list_data_sets_error_mapper
from ..errors.list_deployments_error import ListDeploymentsErrorBody, list_deployments_error_mapper
from ..errors.start_application_error import StartApplicationErrorBody, start_application_error_mapper
from ..errors.start_batch_job_error import StartBatchJobErrorBody, start_batch_job_error_mapper
from ..errors.stop_application_error import StopApplicationErrorBody, stop_application_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.applications_batch_job_executions_cancel_request import (
    ApplicationsBatchJobExecutionsCancelRequest,
    ApplicationsBatchJobExecutionsCancelRequestDict,
)
from ..models.applications_batch_job_request import ApplicationsBatchJobRequest, ApplicationsBatchJobRequestDict
from ..models.applications_dataset_import_task_request import (
    ApplicationsDatasetImportTaskRequest,
    ApplicationsDatasetImportTaskRequestDict,
)
from ..models.applications_deployments_request import ApplicationsDeploymentsRequest, ApplicationsDeploymentsRequestDict
from ..models.applications_request import ApplicationsRequest, ApplicationsRequestDict
from ..models.applications_request_update_application import (
    ApplicationsRequestUpdateApplication,
    ApplicationsRequestUpdateApplicationDict,
)
from ..models.applications_stop_request import ApplicationsStopRequest, ApplicationsStopRequestDict
from ..models.create_application_response import CreateApplicationResponse
from ..models.create_data_set_import_task_response import CreateDataSetImportTaskResponse
from ..models.create_deployment_response import CreateDeploymentResponse
from ..models.get_application_response import GetApplicationResponse
from ..models.get_application_version_response import GetApplicationVersionResponse
from ..models.get_batch_job_execution_response import GetBatchJobExecutionResponse
from ..models.get_data_set_details_response import GetDataSetDetailsResponse
from ..models.get_data_set_import_task_response import GetDataSetImportTaskResponse
from ..models.get_deployment_response import GetDeploymentResponse
from ..models.list_application_versions_response import ListApplicationVersionsResponse
from ..models.list_applications_response import ListApplicationsResponse
from ..models.list_batch_job_definitions_response import ListBatchJobDefinitionsResponse
from ..models.list_batch_job_executions_response import ListBatchJobExecutionsResponse
from ..models.list_data_set_import_history_response import ListDataSetImportHistoryResponse
from ..models.list_data_sets_response import ListDataSetsResponse
from ..models.list_deployments_response import ListDeploymentsResponse
from ..models.start_batch_job_response import StartBatchJobResponse
from ..models.update_application_response import UpdateApplicationResponse
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def cancel_batch_job_execution(
        self,
        application_id: str,
        execution_id: str,
        *,
        body: (
            ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels the running of a specific batch job execution.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            body: The request body.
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
            self._with_raw_response.cancel_batch_job_execution(
                application_id, execution_id, body=body, request_options=request_options
            ),
        )

    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates a new application with given parameters. Requires an existing runtime environment and application
        definition file.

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
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def create_data_set_import_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataSetImportTaskResponse:
        """Starts a data set import task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to import data sets.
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
            self._with_raw_response.create_data_set_import_task(
                application_id, body=body, request_options=request_options
            ),
        )

    def create_deployment(
        self,
        application_id: str,
        *,
        body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates and starts a deployment to deploy an application into a runtime environment.

        Args:
            application_id: The application identifier.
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
            self._with_raw_response.create_deployment(application_id, body=body, request_options=request_options)
        )

    def delete_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific application. You cannot delete a running application.

        Args:
            application_id: The unique identifier of the application you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_application(application_id, request_options=request_options))

    def delete_application_from_environment(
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
            self._with_raw_response.delete_application_from_environment(
                application_id, environment_id, request_options=request_options
            ),
        )

    def get_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Describes the details of a specific application.

        Args:
            application_id: The identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_application(application_id, request_options=request_options))

    def get_application_version(
        self, application_id: str, application_version: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationVersionResponse:
        """Returns details about a specific version of a specific application.

        Args:
            application_id: The unique identifier of the application.
            application_version: The specific version of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_application_version(
                application_id, application_version, request_options=request_options
            ),
        )

    def get_batch_job_execution(
        self, application_id: str, execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBatchJobExecutionResponse:
        """Gets the details of a specific batch job execution for a specific application.

        Args:
            application_id: The identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_batch_job_execution(
                application_id, execution_id, request_options=request_options
            ),
        )

    def get_data_set_details(
        self, application_id: str, data_set_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSetDetailsResponse:
        """Gets the details of a specific data set.

        Args:
            application_id: The unique identifier of the application that this data set is associated with.
            data_set_name: The name of the data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ExecutionTimeoutException InternalServerException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | ExecutionTimeoutException
                | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_set_details(application_id, data_set_name, request_options=request_options)
        )

    def get_data_set_import_task(
        self, application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSetImportTaskResponse:
        """Gets the status of a data set import task initiated with the CreateDataSetImportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetImportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_set_import_task(application_id, task_id, request_options=request_options)
        )

    def get_deployment(
        self, deployment_id: str, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets details of a specific deployment with a given deployment identifier.

        Args:
            deployment_id: The unique identifier for the deployment.
            application_id: The unique identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_deployment(deployment_id, application_id, request_options=request_options)
        )

    def list_application_versions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationVersionsResponse:
        """Returns a list of the application versions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of application versions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_application_versions(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        environment_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists the applications associated with a specific Amazon Web Services account. You can provide the unique
        identifier of a specific runtime environment in a query parameter to see all applications associated with that
        environment.

        Args:
            next_token: A pagination token to control the number of applications displayed in the list.
            max_results: The maximum number of applications to return.
            names: The names of the applications.
            environment_id: The unique identifier of the runtime environment where the applications are deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_applications(
                next_token=next_token,
                max_results=max_results,
                names=names,
                environment_id=environment_id,
                request_options=request_options,
            ),
        )

    def list_batch_job_definitions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBatchJobDefinitionsResponse:
        """Lists all the available batch job definitions based on the batch job resources uploaded during the
        application creation. You can use the batch job definitions in the list to start a batch job.

        Args:
            application_id: The identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of batch job definitions to return.
            prefix: If the batch job definition is a FileBatchJobDefinition, the prefix allows you to search on the file
                names of FileBatchJobDefinitions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_batch_job_definitions(
                application_id,
                next_token=next_token,
                max_results=max_results,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    def list_batch_job_executions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        execution_ids: list[str] | None = None,
        job_name: str | None = None,
        status: str | None = None,
        started_after: RFC3339DateTime | None = None,
        started_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBatchJobExecutionsResponse:
        """Lists historical, current, and scheduled batch job executions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token to control the number of batch job executions displayed in the list.
            max_results: The maximum number of batch job executions to return.
            execution_ids: The unique identifier of each batch job execution.
            job_name: The name of each batch job execution.
            status: The status of the batch job executions.
            started_after: The time after which the batch job executions started.
            started_before: The time before the batch job executions started.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_batch_job_executions(
                application_id,
                next_token=next_token,
                max_results=max_results,
                execution_ids=execution_ids,
                job_name=job_name,
                status=status,
                started_after=started_after,
                started_before=started_before,
                request_options=request_options,
            ),
        )

    def list_data_set_import_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSetImportHistoryResponse:
        """Lists the data set imports for the specified application.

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
            self._with_raw_response.list_data_set_import_history(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_data_sets(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        name_filter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSetsResponse:
        """Lists the data sets imported for a specific application. In Amazon Web Services Mainframe Modernization, data
        sets are associated with applications deployed on runtime environments. This is known as importing data sets.
        Currently, Amazon Web Services Mainframe Modernization can import data sets into catalogs using
        CreateDataSetImportTask.

        Args:
            application_id: The unique identifier of the application for which you want to list the associated data
                sets.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            prefix: The prefix of the data set name, which you can use to filter the list of data sets.
            name_filter: Filter dataset name matching the specified pattern. Can use * and % as wild cards.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ExecutionTimeoutException InternalServerException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | ExecutionTimeoutException
                | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_sets(
                application_id,
                next_token=next_token,
                max_results=max_results,
                prefix=prefix,
                name_filter=name_filter,
                request_options=request_options,
            ),
        )

    def list_deployments(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDeploymentsResponse:
        """Returns a list of all deployments of a specific application. A deployment is a combination of a specific
        application and a specific version of that application. Each deployment is mapped to a particular application
        version.

        Args:
            application_id: The application identifier.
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
            self._with_raw_response.list_deployments(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts an application that is currently stopped.

        Args:
            application_id: The unique identifier of the application you want to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_application(application_id, request_options=request_options))

    def start_batch_job(
        self,
        application_id: str,
        *,
        body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartBatchJobResponse:
        """Starts a batch job and returns the unique identifier of this execution of the batch job. The associated
        application must be running in order to start the batch job.

        Args:
            application_id: The unique identifier of the application associated with this batch job.
            body: The request body.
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
            self._with_raw_response.start_batch_job(application_id, body=body, request_options=request_options)
        )

    def stop_application(
        self,
        application_id: str,
        *,
        body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops a running application.

        Args:
            application_id: The unique identifier of the application you want to stop.
            body: The request body.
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
            self._with_raw_response.stop_application(application_id, body=body, request_options=request_options)
        )

    def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates an application and creates a new version.

        Args:
            application_id: The unique identifier of the application you want to update.
            body: The request body.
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
            self._with_raw_response.update_application(application_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def cancel_batch_job_execution(
        self,
        application_id: str,
        execution_id: str,
        *,
        body: (
            ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels the running of a specific batch job execution.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            body: The request body.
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
            await self._with_raw_response.cancel_batch_job_execution(
                application_id, execution_id, body=body, request_options=request_options
            ),
        )

    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates a new application with given parameters. Requires an existing runtime environment and application
        definition file.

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
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def create_data_set_import_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataSetImportTaskResponse:
        """Starts a data set import task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to import data sets.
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
            await self._with_raw_response.create_data_set_import_task(
                application_id, body=body, request_options=request_options
            ),
        )

    async def create_deployment(
        self,
        application_id: str,
        *,
        body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates and starts a deployment to deploy an application into a runtime environment.

        Args:
            application_id: The application identifier.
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
            await self._with_raw_response.create_deployment(application_id, body=body, request_options=request_options)
        )

    async def delete_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specific application. You cannot delete a running application.

        Args:
            application_id: The unique identifier of the application you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_application(application_id, request_options=request_options))

    async def delete_application_from_environment(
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
            await self._with_raw_response.delete_application_from_environment(
                application_id, environment_id, request_options=request_options
            ),
        )

    async def get_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Describes the details of a specific application.

        Args:
            application_id: The identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_application(application_id, request_options=request_options))

    async def get_application_version(
        self, application_id: str, application_version: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationVersionResponse:
        """Returns details about a specific version of a specific application.

        Args:
            application_id: The unique identifier of the application.
            application_version: The specific version of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_application_version(
                application_id, application_version, request_options=request_options
            ),
        )

    async def get_batch_job_execution(
        self, application_id: str, execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBatchJobExecutionResponse:
        """Gets the details of a specific batch job execution for a specific application.

        Args:
            application_id: The identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_batch_job_execution(
                application_id, execution_id, request_options=request_options
            ),
        )

    async def get_data_set_details(
        self, application_id: str, data_set_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSetDetailsResponse:
        """Gets the details of a specific data set.

        Args:
            application_id: The unique identifier of the application that this data set is associated with.
            data_set_name: The name of the data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ExecutionTimeoutException InternalServerException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | ExecutionTimeoutException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_set_details(
                application_id, data_set_name, request_options=request_options
            ),
        )

    async def get_data_set_import_task(
        self, application_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSetImportTaskResponse:
        """Gets the status of a data set import task initiated with the CreateDataSetImportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetImportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_set_import_task(
                application_id, task_id, request_options=request_options
            ),
        )

    async def get_deployment(
        self, deployment_id: str, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets details of a specific deployment with a given deployment identifier.

        Args:
            deployment_id: The unique identifier for the deployment.
            application_id: The unique identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment(deployment_id, application_id, request_options=request_options)
        )

    async def list_application_versions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationVersionsResponse:
        """Returns a list of the application versions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of application versions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_application_versions(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        environment_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists the applications associated with a specific Amazon Web Services account. You can provide the unique
        identifier of a specific runtime environment in a query parameter to see all applications associated with that
        environment.

        Args:
            next_token: A pagination token to control the number of applications displayed in the list.
            max_results: The maximum number of applications to return.
            names: The names of the applications.
            environment_id: The unique identifier of the runtime environment where the applications are deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_applications(
                next_token=next_token,
                max_results=max_results,
                names=names,
                environment_id=environment_id,
                request_options=request_options,
            ),
        )

    async def list_batch_job_definitions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBatchJobDefinitionsResponse:
        """Lists all the available batch job definitions based on the batch job resources uploaded during the
        application creation. You can use the batch job definitions in the list to start a batch job.

        Args:
            application_id: The identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of batch job definitions to return.
            prefix: If the batch job definition is a FileBatchJobDefinition, the prefix allows you to search on the file
                names of FileBatchJobDefinitions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_batch_job_definitions(
                application_id,
                next_token=next_token,
                max_results=max_results,
                prefix=prefix,
                request_options=request_options,
            ),
        )

    async def list_batch_job_executions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        execution_ids: list[str] | None = None,
        job_name: str | None = None,
        status: str | None = None,
        started_after: RFC3339DateTime | None = None,
        started_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBatchJobExecutionsResponse:
        """Lists historical, current, and scheduled batch job executions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token to control the number of batch job executions displayed in the list.
            max_results: The maximum number of batch job executions to return.
            execution_ids: The unique identifier of each batch job execution.
            job_name: The name of each batch job execution.
            status: The status of the batch job executions.
            started_after: The time after which the batch job executions started.
            started_before: The time before the batch job executions started.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_batch_job_executions(
                application_id,
                next_token=next_token,
                max_results=max_results,
                execution_ids=execution_ids,
                job_name=job_name,
                status=status,
                started_after=started_after,
                started_before=started_before,
                request_options=request_options,
            ),
        )

    async def list_data_set_import_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSetImportHistoryResponse:
        """Lists the data set imports for the specified application.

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
            await self._with_raw_response.list_data_set_import_history(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_data_sets(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        name_filter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSetsResponse:
        """Lists the data sets imported for a specific application. In Amazon Web Services Mainframe Modernization, data
        sets are associated with applications deployed on runtime environments. This is known as importing data sets.
        Currently, Amazon Web Services Mainframe Modernization can import data sets into catalogs using
        CreateDataSetImportTask.

        Args:
            application_id: The unique identifier of the application for which you want to list the associated data
                sets.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            prefix: The prefix of the data set name, which you can use to filter the list of data sets.
            name_filter: Filter dataset name matching the specified pattern. Can use * and % as wild cards.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ExecutionTimeoutException InternalServerException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | ExecutionTimeoutException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_sets(
                application_id,
                next_token=next_token,
                max_results=max_results,
                prefix=prefix,
                name_filter=name_filter,
                request_options=request_options,
            ),
        )

    async def list_deployments(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDeploymentsResponse:
        """Returns a list of all deployments of a specific application. A deployment is a combination of a specific
        application and a specific version of that application. Each deployment is mapped to a particular application
        version.

        Args:
            application_id: The application identifier.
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
            await self._with_raw_response.list_deployments(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts an application that is currently stopped.

        Args:
            application_id: The unique identifier of the application you want to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_application(application_id, request_options=request_options))

    async def start_batch_job(
        self,
        application_id: str,
        *,
        body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartBatchJobResponse:
        """Starts a batch job and returns the unique identifier of this execution of the batch job. The associated
        application must be running in order to start the batch job.

        Args:
            application_id: The unique identifier of the application associated with this batch job.
            body: The request body.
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
            await self._with_raw_response.start_batch_job(application_id, body=body, request_options=request_options)
        )

    async def stop_application(
        self,
        application_id: str,
        *,
        body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops a running application.

        Args:
            application_id: The unique identifier of the application you want to stop.
            body: The request body.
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
            await self._with_raw_response.stop_application(application_id, body=body, request_options=request_options)
        )

    async def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates an application and creates a new version.

        Args:
            application_id: The unique identifier of the application you want to update.
            body: The request body.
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
            await self._with_raw_response.update_application(application_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_batch_job_execution(
        self,
        application_id: str,
        execution_id: str,
        *,
        body: (
            ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelBatchJobExecutionErrorBody]:
        """Cancels the running of a specific batch job execution.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/applications/{applicationId}/batch-job-executions/{executionId}/cancel"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_batch_job_execution_error_mapper,
            request_options=request_options,
        )

    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates a new application with given parameters. Requires an existing runtime environment and application
        definition file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def create_data_set_import_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetImportTaskResponse, CreateDataSetImportTaskErrorBody]:
        """Starts a data set import task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to import data sets.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/dataset-import-task"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataSetImportTaskResponse],
            error_mapper=create_data_set_import_task_error_mapper,
            request_options=request_options,
        )

    def create_deployment(
        self,
        application_id: str,
        *,
        body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]:
        """Creates and starts a deployment to deploy an application into a runtime environment.

        Args:
            application_id: The application identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/deployments"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes a specific application. You cannot delete a running application.

        Args:
            application_id: The unique identifier of the application you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def delete_application_from_environment(
        self, application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironmentErrorBody]:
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
            error_mapper=delete_application_from_environment_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Describes the details of a specific application.

        Args:
            application_id: The identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def get_application_version(
        self, application_id: str, application_version: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationVersionResponse, GetApplicationVersionErrorBody]:
        """Returns details about a specific version of a specific application.

        Args:
            application_id: The unique identifier of the application.
            application_version: The specific version of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/versions/{applicationVersion}"),
            path_params=[
                param[str]("applicationId", application_id),
                param[int]("applicationVersion", application_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationVersionResponse],
            error_mapper=get_application_version_error_mapper,
            request_options=request_options,
        )

    def get_batch_job_execution(
        self, application_id: str, execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchJobExecutionResponse, GetBatchJobExecutionErrorBody]:
        """Gets the details of a specific batch job execution for a specific application.

        Args:
            application_id: The identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions/{executionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBatchJobExecutionResponse],
            error_mapper=get_batch_job_execution_error_mapper,
            request_options=request_options,
        )

    def get_data_set_details(
        self, application_id: str, data_set_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetDetailsResponse, GetDataSetDetailsErrorBody]:
        """Gets the details of a specific data set.

        Args:
            application_id: The unique identifier of the application that this data set is associated with.
            data_set_name: The name of the data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/datasets/{dataSetName}"),
            path_params=[param[str]("applicationId", application_id), param[str]("dataSetName", data_set_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSetDetailsResponse],
            error_mapper=get_data_set_details_error_mapper,
            request_options=request_options,
        )

    def get_data_set_import_task(
        self, application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetImportTaskResponse, GetDataSetImportTaskErrorBody]:
        """Gets the status of a data set import task initiated with the CreateDataSetImportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetImportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-import-tasks/{taskId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSetImportTaskResponse],
            error_mapper=get_data_set_import_task_error_mapper,
            request_options=request_options,
        )

    def get_deployment(
        self, deployment_id: str, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]:
        """Gets details of a specific deployment with a given deployment identifier.

        Args:
            deployment_id: The unique identifier for the deployment.
            application_id: The unique identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id), param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    def list_application_versions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationVersionsResponse, ListApplicationVersionsErrorBody]:
        """Returns a list of the application versions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of application versions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/versions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationVersionsResponse],
            error_mapper=list_application_versions_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        environment_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists the applications associated with a specific Amazon Web Services account. You can provide the unique
        identifier of a specific runtime environment in a query parameter to see all applications associated with that
        environment.

        Args:
            next_token: A pagination token to control the number of applications displayed in the list.
            max_results: The maximum number of applications to return.
            names: The names of the applications.
            environment_id: The unique identifier of the runtime environment where the applications are deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("names", names),
                param[str | None]("environmentId", environment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def list_batch_job_definitions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobDefinitionsResponse, ListBatchJobDefinitionsErrorBody]:
        """Lists all the available batch job definitions based on the batch job resources uploaded during the
        application creation. You can use the batch job definitions in the list to start a batch job.

        Args:
            application_id: The identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of batch job definitions to return.
            prefix: If the batch job definition is a FileBatchJobDefinition, the prefix allows you to search on the file
                names of FileBatchJobDefinitions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-definitions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("prefix", prefix),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBatchJobDefinitionsResponse],
            error_mapper=list_batch_job_definitions_error_mapper,
            request_options=request_options,
        )

    def list_batch_job_executions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        execution_ids: list[str] | None = None,
        job_name: str | None = None,
        status: str | None = None,
        started_after: RFC3339DateTime | None = None,
        started_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobExecutionsResponse, ListBatchJobExecutionsErrorBody]:
        """Lists historical, current, and scheduled batch job executions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token to control the number of batch job executions displayed in the list.
            max_results: The maximum number of batch job executions to return.
            execution_ids: The unique identifier of each batch job execution.
            job_name: The name of each batch job execution.
            status: The status of the batch job executions.
            started_after: The time after which the batch job executions started.
            started_before: The time before the batch job executions started.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("executionIds", execution_ids),
                param[str | None]("jobName", job_name),
                param[str | None]("status", status),
                param[RFC3339DateTime | None]("startedAfter", started_after),
                param[RFC3339DateTime | None]("startedBefore", started_before),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBatchJobExecutionsResponse],
            error_mapper=list_batch_job_executions_error_mapper,
            request_options=request_options,
        )

    def list_data_set_import_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetImportHistoryResponse, ListDataSetImportHistoryErrorBody]:
        """Lists the data set imports for the specified application.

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
            url_template=self._server.default("/applications/{applicationId}/dataset-import-tasks"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSetImportHistoryResponse],
            error_mapper=list_data_set_import_history_error_mapper,
            request_options=request_options,
        )

    def list_data_sets(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        name_filter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]:
        """Lists the data sets imported for a specific application. In Amazon Web Services Mainframe Modernization, data
        sets are associated with applications deployed on runtime environments. This is known as importing data sets.
        Currently, Amazon Web Services Mainframe Modernization can import data sets into catalogs using
        CreateDataSetImportTask.

        Args:
            application_id: The unique identifier of the application for which you want to list the associated data
                sets.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            prefix: The prefix of the data set name, which you can use to filter the list of data sets.
            name_filter: Filter dataset name matching the specified pattern. Can use * and % as wild cards.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/datasets"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("prefix", prefix),
                param[str | None]("nameFilter", name_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSetsResponse],
            error_mapper=list_data_sets_error_mapper,
            request_options=request_options,
        )

    def list_deployments(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]:
        """Returns a list of all deployments of a specific application. A deployment is a combination of a specific
        application and a specific version of that application. Each deployment is mapped to a particular application
        version.

        Args:
            application_id: The application identifier.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/deployments"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDeploymentsResponse],
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    def start_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartApplicationErrorBody]:
        """Starts an application that is currently stopped.

        Args:
            application_id: The unique identifier of the application you want to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/start"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_application_error_mapper,
            request_options=request_options,
        )

    def start_batch_job(
        self,
        application_id: str,
        *,
        body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBatchJobResponse, StartBatchJobErrorBody]:
        """Starts a batch job and returns the unique identifier of this execution of the batch job. The associated
        application must be running in order to start the batch job.

        Args:
            application_id: The unique identifier of the application associated with this batch job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/batch-job"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartBatchJobResponse],
            error_mapper=start_batch_job_error_mapper,
            request_options=request_options,
        )

    def stop_application(
        self,
        application_id: str,
        *,
        body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopApplicationErrorBody]:
        """Stops a running application.

        Args:
            application_id: The unique identifier of the application you want to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/stop"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsStopRequest | ApplicationsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_application_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates an application and creates a new version.

        Args:
            application_id: The unique identifier of the application you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_batch_job_execution(
        self,
        application_id: str,
        execution_id: str,
        *,
        body: (
            ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelBatchJobExecutionErrorBody]:
        """Cancels the running of a specific batch job execution.

        Args:
            application_id: The unique identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/applications/{applicationId}/batch-job-executions/{executionId}/cancel"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_batch_job_execution_error_mapper,
            request_options=request_options,
        )

    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates a new application with given parameters. Requires an existing runtime environment and application
        definition file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def create_data_set_import_task(
        self,
        application_id: str,
        *,
        body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataSetImportTaskResponse, CreateDataSetImportTaskErrorBody]:
        """Starts a data set import task for a specific application.

        Args:
            application_id: The unique identifier of the application for which you want to import data sets.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/dataset-import-task"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataSetImportTaskResponse],
            error_mapper=create_data_set_import_task_error_mapper,
            request_options=request_options,
        )

    async def create_deployment(
        self,
        application_id: str,
        *,
        body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]:
        """Creates and starts a deployment to deploy an application into a runtime environment.

        Args:
            application_id: The application identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/deployments"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes a specific application. You cannot delete a running application.

        Args:
            application_id: The unique identifier of the application you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application_from_environment(
        self, application_id: str, environment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironmentErrorBody]:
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
            error_mapper=delete_application_from_environment_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Describes the details of a specific application.

        Args:
            application_id: The identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def get_application_version(
        self, application_id: str, application_version: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationVersionResponse, GetApplicationVersionErrorBody]:
        """Returns details about a specific version of a specific application.

        Args:
            application_id: The unique identifier of the application.
            application_version: The specific version of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/versions/{applicationVersion}"),
            path_params=[
                param[str]("applicationId", application_id),
                param[int]("applicationVersion", application_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationVersionResponse],
            error_mapper=get_application_version_error_mapper,
            request_options=request_options,
        )

    async def get_batch_job_execution(
        self, application_id: str, execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchJobExecutionResponse, GetBatchJobExecutionErrorBody]:
        """Gets the details of a specific batch job execution for a specific application.

        Args:
            application_id: The identifier of the application.
            execution_id: The unique identifier of the batch job execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions/{executionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("executionId", execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBatchJobExecutionResponse],
            error_mapper=get_batch_job_execution_error_mapper,
            request_options=request_options,
        )

    async def get_data_set_details(
        self, application_id: str, data_set_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetDetailsResponse, GetDataSetDetailsErrorBody]:
        """Gets the details of a specific data set.

        Args:
            application_id: The unique identifier of the application that this data set is associated with.
            data_set_name: The name of the data set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/datasets/{dataSetName}"),
            path_params=[param[str]("applicationId", application_id), param[str]("dataSetName", data_set_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSetDetailsResponse],
            error_mapper=get_data_set_details_error_mapper,
            request_options=request_options,
        )

    async def get_data_set_import_task(
        self, application_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSetImportTaskResponse, GetDataSetImportTaskErrorBody]:
        """Gets the status of a data set import task initiated with the CreateDataSetImportTask operation.

        Args:
            application_id: The application identifier.
            task_id: The task identifier returned by the CreateDataSetImportTask operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dataset-import-tasks/{taskId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSetImportTaskResponse],
            error_mapper=get_data_set_import_task_error_mapper,
            request_options=request_options,
        )

    async def get_deployment(
        self, deployment_id: str, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]:
        """Gets details of a specific deployment with a given deployment identifier.

        Args:
            deployment_id: The unique identifier for the deployment.
            application_id: The unique identifier of the application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id), param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    async def list_application_versions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationVersionsResponse, ListApplicationVersionsErrorBody]:
        """Returns a list of the application versions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of application versions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/versions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationVersionsResponse],
            error_mapper=list_application_versions_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        names: list[str] | None = None,
        environment_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists the applications associated with a specific Amazon Web Services account. You can provide the unique
        identifier of a specific runtime environment in a query parameter to see all applications associated with that
        environment.

        Args:
            next_token: A pagination token to control the number of applications displayed in the list.
            max_results: The maximum number of applications to return.
            names: The names of the applications.
            environment_id: The unique identifier of the runtime environment where the applications are deployed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("names", names),
                param[str | None]("environmentId", environment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def list_batch_job_definitions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobDefinitionsResponse, ListBatchJobDefinitionsErrorBody]:
        """Lists all the available batch job definitions based on the batch job resources uploaded during the
        application creation. You can use the batch job definitions in the list to start a batch job.

        Args:
            application_id: The identifier of the application.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of batch job definitions to return.
            prefix: If the batch job definition is a FileBatchJobDefinition, the prefix allows you to search on the file
                names of FileBatchJobDefinitions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-definitions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("prefix", prefix),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBatchJobDefinitionsResponse],
            error_mapper=list_batch_job_definitions_error_mapper,
            request_options=request_options,
        )

    async def list_batch_job_executions(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        execution_ids: list[str] | None = None,
        job_name: str | None = None,
        status: str | None = None,
        started_after: RFC3339DateTime | None = None,
        started_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchJobExecutionsResponse, ListBatchJobExecutionsErrorBody]:
        """Lists historical, current, and scheduled batch job executions for a specific application.

        Args:
            application_id: The unique identifier of the application.
            next_token: A pagination token to control the number of batch job executions displayed in the list.
            max_results: The maximum number of batch job executions to return.
            execution_ids: The unique identifier of each batch job execution.
            job_name: The name of each batch job execution.
            status: The status of the batch job executions.
            started_after: The time after which the batch job executions started.
            started_before: The time before the batch job executions started.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/batch-job-executions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("executionIds", execution_ids),
                param[str | None]("jobName", job_name),
                param[str | None]("status", status),
                param[RFC3339DateTime | None]("startedAfter", started_after),
                param[RFC3339DateTime | None]("startedBefore", started_before),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBatchJobExecutionsResponse],
            error_mapper=list_batch_job_executions_error_mapper,
            request_options=request_options,
        )

    async def list_data_set_import_history(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetImportHistoryResponse, ListDataSetImportHistoryErrorBody]:
        """Lists the data set imports for the specified application.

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
            url_template=self._server.default("/applications/{applicationId}/dataset-import-tasks"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSetImportHistoryResponse],
            error_mapper=list_data_set_import_history_error_mapper,
            request_options=request_options,
        )

    async def list_data_sets(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        prefix: str | None = None,
        name_filter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]:
        """Lists the data sets imported for a specific application. In Amazon Web Services Mainframe Modernization, data
        sets are associated with applications deployed on runtime environments. This is known as importing data sets.
        Currently, Amazon Web Services Mainframe Modernization can import data sets into catalogs using
        CreateDataSetImportTask.

        Args:
            application_id: The unique identifier of the application for which you want to list the associated data
                sets.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            prefix: The prefix of the data set name, which you can use to filter the list of data sets.
            name_filter: Filter dataset name matching the specified pattern. Can use * and % as wild cards.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/datasets"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("prefix", prefix),
                param[str | None]("nameFilter", name_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSetsResponse],
            error_mapper=list_data_sets_error_mapper,
            request_options=request_options,
        )

    async def list_deployments(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]:
        """Returns a list of all deployments of a specific application. A deployment is a combination of a specific
        application and a specific version of that application. Each deployment is mapped to a particular application
        version.

        Args:
            application_id: The application identifier.
            next_token: A pagination token returned from a previous call to this operation. This specifies the next item
                to return. To return to the beginning of the list, exclude this parameter.
            max_results: The maximum number of objects to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/deployments"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDeploymentsResponse],
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    async def start_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartApplicationErrorBody]:
        """Starts an application that is currently stopped.

        Args:
            application_id: The unique identifier of the application you want to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/start"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_application_error_mapper,
            request_options=request_options,
        )

    async def start_batch_job(
        self,
        application_id: str,
        *,
        body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBatchJobResponse, StartBatchJobErrorBody]:
        """Starts a batch job and returns the unique identifier of this execution of the batch job. The associated
        application must be running in order to start the batch job.

        Args:
            application_id: The unique identifier of the application associated with this batch job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/batch-job"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartBatchJobResponse],
            error_mapper=start_batch_job_error_mapper,
            request_options=request_options,
        )

    async def stop_application(
        self,
        application_id: str,
        *,
        body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopApplicationErrorBody]:
        """Stops a running application.

        Args:
            application_id: The unique identifier of the application you want to stop.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/stop"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsStopRequest | ApplicationsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_application_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates an application and creates a new version.

        Args:
            application_id: The unique identifier of the application you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
