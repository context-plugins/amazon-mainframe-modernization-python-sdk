<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_mainframe_modernization/apis/applications.py` · 23 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.cancel_batch_job_execution

- **Route**: `POST /applications/{applicationId}/batch-job-executions/{executionId}/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_batch_job_execution(application_id: str, execution_id: str, *, body: ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `execution_id`
- **Params**: `application_id` — path `applicationId` · `execution_id` — path `executionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelBatchJobExecutionErrorBody]`
- **Error**: `CancelBatchJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsBatchJobExecutionsCancelRequest` | `amazon_mainframe_modernization/models/applications_batch_job_executions_cancel_request.py` |
| `ApplicationsBatchJobExecutionsCancelRequestDict` | `amazon_mainframe_modernization/models/applications_batch_job_executions_cancel_request.py` |
| `CancelBatchJobExecutionErrorBody` | `amazon_mainframe_modernization/errors/cancel_batch_job_execution_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.create_application

- **Route**: `POST /applications`
- **Auth**: `sigv4`
- **Signature**: `def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApplicationResponse`
- **Returns (raw)**: `ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequest` | `amazon_mainframe_modernization/models/applications_request.py` |
| `ApplicationsRequestDict` | `amazon_mainframe_modernization/models/applications_request.py` |
| `CreateApplicationResponse` | `amazon_mainframe_modernization/models/create_application_response.py` |
| `CreateApplicationErrorBody` | `amazon_mainframe_modernization/errors/create_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.create_data_set_import_task

- **Route**: `POST /applications/{applicationId}/dataset-import-task`
- **Auth**: `sigv4`
- **Signature**: `def create_data_set_import_task(application_id: str, *, body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `CreateDataSetImportTaskResponse`
- **Returns (raw)**: `ApiResult[CreateDataSetImportTaskResponse, CreateDataSetImportTaskErrorBody]`
- **Error**: `CreateDataSetImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsDatasetImportTaskRequest` | `amazon_mainframe_modernization/models/applications_dataset_import_task_request.py` |
| `ApplicationsDatasetImportTaskRequestDict` | `amazon_mainframe_modernization/models/applications_dataset_import_task_request.py` |
| `CreateDataSetImportTaskResponse` | `amazon_mainframe_modernization/models/create_data_set_import_task_response.py` |
| `CreateDataSetImportTaskErrorBody` | `amazon_mainframe_modernization/errors/create_data_set_import_task_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.create_deployment

- **Route**: `POST /applications/{applicationId}/deployments`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment(application_id: str, *, body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `CreateDeploymentResponse`
- **Returns (raw)**: `ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]`
- **Error**: `CreateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsDeploymentsRequest` | `amazon_mainframe_modernization/models/applications_deployments_request.py` |
| `ApplicationsDeploymentsRequestDict` | `amazon_mainframe_modernization/models/applications_deployments_request.py` |
| `CreateDeploymentResponse` | `amazon_mainframe_modernization/models/create_deployment_response.py` |
| `CreateDeploymentErrorBody` | `amazon_mainframe_modernization/errors/create_deployment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.delete_application

- **Route**: `DELETE /applications/{applicationId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationErrorBody` | `amazon_mainframe_modernization/errors/delete_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.delete_application_from_environment

- **Route**: `DELETE /applications/{applicationId}/environment/{environmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_application_from_environment(application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `environment_id`
- **Params**: `application_id` — path `applicationId` · `environment_id` — path `environmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationFromEnvironmentErrorBody]`
- **Error**: `DeleteApplicationFromEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationFromEnvironmentErrorBody` | `amazon_mainframe_modernization/errors/delete_application_from_environment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.get_application

- **Route**: `GET /applications/{applicationId}`
- **Auth**: `sigv4`
- **Signature**: `def get_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `GetApplicationResponse`
- **Returns (raw)**: `ApiResult[GetApplicationResponse, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationResponse` | `amazon_mainframe_modernization/models/get_application_response.py` |
| `GetApplicationErrorBody` | `amazon_mainframe_modernization/errors/get_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.get_application_version

- **Route**: `GET /applications/{applicationId}/versions/{applicationVersion}`
- **Auth**: `sigv4`
- **Signature**: `def get_application_version(application_id: str, application_version: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `application_version`
- **Params**: `application_id` — path `applicationId` · `application_version` — path `applicationVersion`
- **Returns (parsed)**: `GetApplicationVersionResponse`
- **Returns (raw)**: `ApiResult[GetApplicationVersionResponse, GetApplicationVersionErrorBody]`
- **Error**: `GetApplicationVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationVersionResponse` | `amazon_mainframe_modernization/models/get_application_version_response.py` |
| `GetApplicationVersionErrorBody` | `amazon_mainframe_modernization/errors/get_application_version_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.get_batch_job_execution

- **Route**: `GET /applications/{applicationId}/batch-job-executions/{executionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_batch_job_execution(application_id: str, execution_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `execution_id`
- **Params**: `application_id` — path `applicationId` · `execution_id` — path `executionId`
- **Returns (parsed)**: `GetBatchJobExecutionResponse`
- **Returns (raw)**: `ApiResult[GetBatchJobExecutionResponse, GetBatchJobExecutionErrorBody]`
- **Error**: `GetBatchJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBatchJobExecutionResponse` | `amazon_mainframe_modernization/models/get_batch_job_execution_response.py` |
| `GetBatchJobExecutionErrorBody` | `amazon_mainframe_modernization/errors/get_batch_job_execution_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.get_data_set_details

- **Route**: `GET /applications/{applicationId}/datasets/{dataSetName}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_set_details(application_id: str, data_set_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `data_set_name`
- **Params**: `application_id` — path `applicationId` · `data_set_name` — path `dataSetName`
- **Returns (parsed)**: `GetDataSetDetailsResponse`
- **Returns (raw)**: `ApiResult[GetDataSetDetailsResponse, GetDataSetDetailsErrorBody]`
- **Error**: `GetDataSetDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `ExecutionTimeoutException` [504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSetDetailsResponse` | `amazon_mainframe_modernization/models/get_data_set_details_response.py` |
| `GetDataSetDetailsErrorBody` | `amazon_mainframe_modernization/errors/get_data_set_details_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_mainframe_modernization/models/service_unavailable_exception.py` |
| `ExecutionTimeoutException` | `amazon_mainframe_modernization/models/execution_timeout_exception.py` |

### client.applications.get_data_set_import_task

- **Route**: `GET /applications/{applicationId}/dataset-import-tasks/{taskId}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_set_import_task(application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `task_id`
- **Params**: `application_id` — path `applicationId` · `task_id` — path `taskId`
- **Returns (parsed)**: `GetDataSetImportTaskResponse`
- **Returns (raw)**: `ApiResult[GetDataSetImportTaskResponse, GetDataSetImportTaskErrorBody]`
- **Error**: `GetDataSetImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSetImportTaskResponse` | `amazon_mainframe_modernization/models/get_data_set_import_task_response.py` |
| `GetDataSetImportTaskErrorBody` | `amazon_mainframe_modernization/errors/get_data_set_import_task_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.get_deployment

- **Route**: `GET /applications/{applicationId}/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment(deployment_id: str, application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deployment_id`, `application_id`
- **Params**: `deployment_id` — path `deploymentId` · `application_id` — path `applicationId`
- **Returns (parsed)**: `GetDeploymentResponse`
- **Returns (raw)**: `ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]`
- **Error**: `GetDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeploymentResponse` | `amazon_mainframe_modernization/models/get_deployment_response.py` |
| `GetDeploymentErrorBody` | `amazon_mainframe_modernization/errors/get_deployment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_application_versions

- **Route**: `GET /applications/{applicationId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_application_versions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListApplicationVersionsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationVersionsResponse, ListApplicationVersionsErrorBody]`
- **Error**: `ListApplicationVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationVersionsResponse` | `amazon_mainframe_modernization/models/list_application_versions_response.py` |
| `ListApplicationVersionsErrorBody` | `amazon_mainframe_modernization/errors/list_application_versions_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_applications

- **Route**: `GET /applications`
- **Auth**: `sigv4`
- **Signature**: `def list_applications(*, next_token: str | None = None, max_results: int | None = None, names: list[str] | None = None, environment_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `names` — query · `environment_id` — query `environmentId`
- **Returns (parsed)**: `ListApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationsResponse` | `amazon_mainframe_modernization/models/list_applications_response.py` |
| `ListApplicationsErrorBody` | `amazon_mainframe_modernization/errors/list_applications_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_batch_job_definitions

- **Route**: `GET /applications/{applicationId}/batch-job-definitions`
- **Auth**: `sigv4`
- **Signature**: `def list_batch_job_definitions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `prefix` — query
- **Returns (parsed)**: `ListBatchJobDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListBatchJobDefinitionsResponse, ListBatchJobDefinitionsErrorBody]`
- **Error**: `ListBatchJobDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBatchJobDefinitionsResponse` | `amazon_mainframe_modernization/models/list_batch_job_definitions_response.py` |
| `ListBatchJobDefinitionsErrorBody` | `amazon_mainframe_modernization/errors/list_batch_job_definitions_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_batch_job_executions

- **Route**: `GET /applications/{applicationId}/batch-job-executions`
- **Auth**: `sigv4`
- **Signature**: `def list_batch_job_executions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, execution_ids: list[str] | None = None, job_name: str | None = None, status: str | None = None, started_after: RFC3339DateTime | None = None, started_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `execution_ids` — query `executionIds` · `job_name` — query `jobName` · `status` — query · `started_after` — query `startedAfter` · `started_before` — query `startedBefore`
- **Returns (parsed)**: `ListBatchJobExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListBatchJobExecutionsResponse, ListBatchJobExecutionsErrorBody]`
- **Error**: `ListBatchJobExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBatchJobExecutionsResponse` | `amazon_mainframe_modernization/models/list_batch_job_executions_response.py` |
| `ListBatchJobExecutionsErrorBody` | `amazon_mainframe_modernization/errors/list_batch_job_executions_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_data_set_import_history

- **Route**: `GET /applications/{applicationId}/dataset-import-tasks`
- **Auth**: `sigv4`
- **Signature**: `def list_data_set_import_history(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataSetImportHistoryResponse`
- **Returns (raw)**: `ApiResult[ListDataSetImportHistoryResponse, ListDataSetImportHistoryErrorBody]`
- **Error**: `ListDataSetImportHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSetImportHistoryResponse` | `amazon_mainframe_modernization/models/list_data_set_import_history_response.py` |
| `ListDataSetImportHistoryErrorBody` | `amazon_mainframe_modernization/errors/list_data_set_import_history_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.list_data_sets

- **Route**: `GET /applications/{applicationId}/datasets`
- **Auth**: `sigv4`
- **Signature**: `def list_data_sets(application_id: str, *, next_token: str | None = None, max_results: int | None = None, prefix: str | None = None, name_filter: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `prefix` — query · `name_filter` — query `nameFilter`
- **Returns (parsed)**: `ListDataSetsResponse`
- **Returns (raw)**: `ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]`
- **Error**: `ListDataSetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `ExecutionTimeoutException` [504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSetsResponse` | `amazon_mainframe_modernization/models/list_data_sets_response.py` |
| `ListDataSetsErrorBody` | `amazon_mainframe_modernization/errors/list_data_sets_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_mainframe_modernization/models/service_unavailable_exception.py` |
| `ExecutionTimeoutException` | `amazon_mainframe_modernization/models/execution_timeout_exception.py` |

### client.applications.list_deployments

- **Route**: `GET /applications/{applicationId}/deployments`
- **Auth**: `sigv4`
- **Signature**: `def list_deployments(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]`
- **Error**: `ListDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDeploymentsResponse` | `amazon_mainframe_modernization/models/list_deployments_response.py` |
| `ListDeploymentsErrorBody` | `amazon_mainframe_modernization/errors/list_deployments_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.start_application

- **Route**: `POST /applications/{applicationId}/start`
- **Auth**: `sigv4`
- **Signature**: `def start_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartApplicationErrorBody]`
- **Error**: `StartApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartApplicationErrorBody` | `amazon_mainframe_modernization/errors/start_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.start_batch_job

- **Route**: `POST /applications/{applicationId}/batch-job`
- **Auth**: `sigv4`
- **Signature**: `def start_batch_job(application_id: str, *, body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `StartBatchJobResponse`
- **Returns (raw)**: `ApiResult[StartBatchJobResponse, StartBatchJobErrorBody]`
- **Error**: `StartBatchJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsBatchJobRequest` | `amazon_mainframe_modernization/models/applications_batch_job_request.py` |
| `ApplicationsBatchJobRequestDict` | `amazon_mainframe_modernization/models/applications_batch_job_request.py` |
| `StartBatchJobResponse` | `amazon_mainframe_modernization/models/start_batch_job_response.py` |
| `StartBatchJobErrorBody` | `amazon_mainframe_modernization/errors/start_batch_job_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.stop_application

- **Route**: `POST /applications/{applicationId}/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_application(application_id: str, *, body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopApplicationErrorBody]`
- **Error**: `StopApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsStopRequest` | `amazon_mainframe_modernization/models/applications_stop_request.py` |
| `ApplicationsStopRequestDict` | `amazon_mainframe_modernization/models/applications_stop_request.py` |
| `StopApplicationErrorBody` | `amazon_mainframe_modernization/errors/stop_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.applications.update_application

- **Route**: `PATCH /applications/{applicationId}`
- **Auth**: `sigv4`
- **Signature**: `def update_application(application_id: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `UpdateApplicationResponse`
- **Returns (raw)**: `ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequestUpdateApplication` | `amazon_mainframe_modernization/models/applications_request_update_application.py` |
| `ApplicationsRequestUpdateApplicationDict` | `amazon_mainframe_modernization/models/applications_request_update_application.py` |
| `UpdateApplicationResponse` | `amazon_mainframe_modernization/models/update_application_response.py` |
| `UpdateApplicationErrorBody` | `amazon_mainframe_modernization/errors/update_application_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

