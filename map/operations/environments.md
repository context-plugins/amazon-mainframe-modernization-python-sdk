<!-- Generated file — do not edit; regenerated with the SDK. -->

# Environments — operations

Accessor: `client.environments` · Source: `amazon_mainframe_modernization/apis/environments.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environments.create_environment

- **Route**: `POST /environments`
- **Auth**: `sigv4`
- **Signature**: `def create_environment(*, body: EnvironmentsRequest | EnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEnvironmentResponse`
- **Returns (raw)**: `ApiResult[CreateEnvironmentResponse, CreateEnvironmentErrorBody]`
- **Error**: `CreateEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnvironmentsRequest` | `amazon_mainframe_modernization/models/environments_request.py` |
| `EnvironmentsRequestDict` | `amazon_mainframe_modernization/models/environments_request.py` |
| `CreateEnvironmentResponse` | `amazon_mainframe_modernization/models/create_environment_response.py` |
| `CreateEnvironmentErrorBody` | `amazon_mainframe_modernization/errors/create_environment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.environments.delete_application_from_environment2

- **Route**: `DELETE /applications/{applicationId}/environment/{environmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_application_from_environment2(application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `environment_id`
- **Params**: `application_id` — path `applicationId` · `environment_id` — path `environmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationFromEnvironment2ErrorBody]`
- **Error**: `DeleteApplicationFromEnvironment2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationFromEnvironment2ErrorBody` | `amazon_mainframe_modernization/errors/delete_application_from_environment2_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.environments.delete_environment

- **Route**: `DELETE /environments/{environmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment(environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `environment_id`
- **Params**: `environment_id` — path `environmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEnvironmentErrorBody]`
- **Error**: `DeleteEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEnvironmentErrorBody` | `amazon_mainframe_modernization/errors/delete_environment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.environments.get_environment

- **Route**: `GET /environments/{environmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_environment(environment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `environment_id`
- **Params**: `environment_id` — path `environmentId`
- **Returns (parsed)**: `GetEnvironmentResponse`
- **Returns (raw)**: `ApiResult[GetEnvironmentResponse, GetEnvironmentErrorBody]`
- **Error**: `GetEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEnvironmentResponse` | `amazon_mainframe_modernization/models/get_environment_response.py` |
| `GetEnvironmentErrorBody` | `amazon_mainframe_modernization/errors/get_environment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.environments.list_environments

- **Route**: `GET /environments`
- **Auth**: `sigv4`
- **Signature**: `def list_environments(*, next_token: str | None = None, max_results: int | None = None, names: list[str] | None = None, engine_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `names` — query · `engine_type` — query `engineType`
- **Returns (parsed)**: `ListEnvironmentsResponse`
- **Returns (raw)**: `ApiResult[ListEnvironmentsResponse, ListEnvironmentsErrorBody]`
- **Error**: `ListEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEnvironmentsResponse` | `amazon_mainframe_modernization/models/list_environments_response.py` |
| `ListEnvironmentsErrorBody` | `amazon_mainframe_modernization/errors/list_environments_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

### client.environments.update_environment

- **Route**: `PATCH /environments/{environmentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_environment(environment_id: str, *, body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `environment_id`
- **Params**: `environment_id` — path `environmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateEnvironmentResponse`
- **Returns (raw)**: `ApiResult[UpdateEnvironmentResponse, UpdateEnvironmentErrorBody]`
- **Error**: `UpdateEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnvironmentsRequestUpdateEnvironment` | `amazon_mainframe_modernization/models/environments_request_update_environment.py` |
| `EnvironmentsRequestUpdateEnvironmentDict` | `amazon_mainframe_modernization/models/environments_request_update_environment.py` |
| `UpdateEnvironmentResponse` | `amazon_mainframe_modernization/models/update_environment_response.py` |
| `UpdateEnvironmentErrorBody` | `amazon_mainframe_modernization/errors/update_environment_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_mainframe_modernization/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_mainframe_modernization/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_mainframe_modernization/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

