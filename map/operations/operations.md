<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_mainframe_modernization/apis/operations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_data_set_export_task

- **Route**: `POST /applications/{applicationId}/dataset-export-task`
- **Auth**: `sigv4`
- **Signature**: `def create_data_set_export_task(application_id: str, *, body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `CreateDataSetExportTaskResponse`
- **Returns (raw)**: `ApiResult[CreateDataSetExportTaskResponse, CreateDataSetExportTaskErrorBody]`
- **Error**: `CreateDataSetExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsDatasetExportTaskRequest` | `amazon_mainframe_modernization/models/applications_dataset_export_task_request.py` |
| `ApplicationsDatasetExportTaskRequestDict` | `amazon_mainframe_modernization/models/applications_dataset_export_task_request.py` |
| `CreateDataSetExportTaskResponse` | `amazon_mainframe_modernization/models/create_data_set_export_task_response.py` |
| `CreateDataSetExportTaskErrorBody` | `amazon_mainframe_modernization/errors/create_data_set_export_task_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.operations.get_data_set_export_task

- **Route**: `GET /applications/{applicationId}/dataset-export-tasks/{taskId}`
- **Auth**: `sigv4`
- **Signature**: `def get_data_set_export_task(application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `task_id`
- **Params**: `application_id` — path `applicationId` · `task_id` — path `taskId`
- **Returns (parsed)**: `GetDataSetExportTaskResponse`
- **Returns (raw)**: `ApiResult[GetDataSetExportTaskResponse, GetDataSetExportTaskErrorBody]`
- **Error**: `GetDataSetExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSetExportTaskResponse` | `amazon_mainframe_modernization/models/get_data_set_export_task_response.py` |
| `GetDataSetExportTaskErrorBody` | `amazon_mainframe_modernization/errors/get_data_set_export_task_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.operations.list_batch_job_restart_points

- **Route**: `GET /applications/{applicationId}/batch-job-executions/{executionId}/steps`
- **Auth**: `sigv4`
- **Signature**: `def list_batch_job_restart_points(application_id: str, execution_id: str, *, auth_secrets_manager_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `execution_id`
- **Params**: `application_id` — path `applicationId` · `execution_id` — path `executionId` · `auth_secrets_manager_arn` — query `authSecretsManagerArn`
- **Returns (parsed)**: `ListBatchJobRestartPointsResponse`
- **Returns (raw)**: `ApiResult[ListBatchJobRestartPointsResponse, ListBatchJobRestartPointsErrorBody]`
- **Error**: `ListBatchJobRestartPointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBatchJobRestartPointsResponse` | `amazon_mainframe_modernization/models/list_batch_job_restart_points_response.py` |
| `ListBatchJobRestartPointsErrorBody` | `amazon_mainframe_modernization/errors/list_batch_job_restart_points_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.operations.list_data_set_export_history

- **Route**: `GET /applications/{applicationId}/dataset-export-tasks`
- **Auth**: `sigv4`
- **Signature**: `def list_data_set_export_history(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataSetExportHistoryResponse`
- **Returns (raw)**: `ApiResult[ListDataSetExportHistoryResponse, ListDataSetExportHistoryErrorBody]`
- **Error**: `ListDataSetExportHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSetExportHistoryResponse` | `amazon_mainframe_modernization/models/list_data_set_export_history_response.py` |
| `ListDataSetExportHistoryErrorBody` | `amazon_mainframe_modernization/errors/list_data_set_export_history_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

