# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonMainframeModernizationClient](amazon_mainframe_modernization/client.py)

## Applications

> Source: [Applications](amazon_mainframe_modernization/apis/applications.py)

<details>
<summary><code>def cancel_batch_job_execution(application_id: str, execution_id: str, *, body: ApplicationsBatchJobExecutionsCancelRequest | ApplicationsBatchJobExecutionsCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelBatchJobExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the running of a specific batch job execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.cancel_batch_job_execution("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchJobExecutionErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.cancel_batch_job_execution(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchJobExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>execution_id</code> | <code>str</code> | The unique identifier of the batch job execution. |
| <code>body</code> | <code>[ApplicationsBatchJobExecutionsCancelRequest](amazon_mainframe_modernization/models/applications_batch_job_executions_cancel_request.py) \| [ApplicationsBatchJobExecutionsCancelRequestDict](amazon_mainframe_modernization/models/applications_batch_job_executions_cancel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelBatchJobExecutionErrorBody](amazon_mainframe_modernization/errors/cancel_batch_job_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelBatchJobExecutionErrorBody](amazon_mainframe_modernization/errors/cancel_batch_job_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new application with given parameters. Requires an existing runtime environment and application definition file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApplicationsRequest](amazon_mainframe_modernization/models/applications_request.py) \| [ApplicationsRequestDict](amazon_mainframe_modernization/models/applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[CreateApplicationResponse](amazon_mainframe_modernization/models/create_application_response.py), [CreateApplicationErrorBody](amazon_mainframe_modernization/errors/create_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateApplicationResponse](amazon_mainframe_modernization/models/create_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApplicationErrorBody](amazon_mainframe_modernization/errors/create_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_data_set_import_task(application_id: str, *, body: ApplicationsDatasetImportTaskRequest | ApplicationsDatasetImportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataSetImportTaskResponse, CreateDataSetImportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a data set import task for a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.create_data_set_import_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetImportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetImportTaskErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.create_data_set_import_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetImportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetImportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application for which you want to import data sets. |
| <code>body</code> | <code>[ApplicationsDatasetImportTaskRequest](amazon_mainframe_modernization/models/applications_dataset_import_task_request.py) \| [ApplicationsDatasetImportTaskRequestDict](amazon_mainframe_modernization/models/applications_dataset_import_task_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[CreateDataSetImportTaskResponse](amazon_mainframe_modernization/models/create_data_set_import_task_response.py), [CreateDataSetImportTaskErrorBody](amazon_mainframe_modernization/errors/create_data_set_import_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataSetImportTaskResponse](amazon_mainframe_modernization/models/create_data_set_import_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataSetImportTaskErrorBody](amazon_mainframe_modernization/errors/create_data_set_import_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment(application_id: str, *, body: ApplicationsDeploymentsRequest | ApplicationsDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and starts a deployment to deploy an application into a runtime environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.create_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.create_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The application identifier. |
| <code>body</code> | <code>[ApplicationsDeploymentsRequest](amazon_mainframe_modernization/models/applications_deployments_request.py) \| [ApplicationsDeploymentsRequestDict](amazon_mainframe_modernization/models/applications_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[CreateDeploymentResponse](amazon_mainframe_modernization/models/create_deployment_response.py), [CreateDeploymentErrorBody](amazon_mainframe_modernization/errors/create_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeploymentResponse](amazon_mainframe_modernization/models/create_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeploymentErrorBody](amazon_mainframe_modernization/errors/create_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific application. You cannot delete a running application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteApplicationErrorBody](amazon_mainframe_modernization/errors/delete_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApplicationErrorBody](amazon_mainframe_modernization/errors/delete_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application_from_environment(application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific application from the specific runtime environment where it was previously deployed. You cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it. This API removes the association of the application with the runtime environment so you can delete the environment smoothly.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.delete_application_from_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationFromEnvironmentErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.delete_application_from_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationFromEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to delete. |
| <code>environment_id</code> | <code>str</code> | The unique identifier of the runtime environment where the application was previously deployed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteApplicationFromEnvironmentErrorBody](amazon_mainframe_modernization/errors/delete_application_from_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApplicationFromEnvironmentErrorBody](amazon_mainframe_modernization/errors/delete_application_from_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the details of a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The identifier of the application. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetApplicationResponse](amazon_mainframe_modernization/models/get_application_response.py), [GetApplicationErrorBody](amazon_mainframe_modernization/errors/get_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApplicationResponse](amazon_mainframe_modernization/models/get_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApplicationErrorBody](amazon_mainframe_modernization/errors/get_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_version(application_id: str, application_version: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApplicationVersionResponse, GetApplicationVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about a specific version of a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_application_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationVersionErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_application_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>application_version</code> | <code>int</code> | The specific version of the application. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetApplicationVersionResponse](amazon_mainframe_modernization/models/get_application_version_response.py), [GetApplicationVersionErrorBody](amazon_mainframe_modernization/errors/get_application_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApplicationVersionResponse](amazon_mainframe_modernization/models/get_application_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApplicationVersionErrorBody](amazon_mainframe_modernization/errors/get_application_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch_job_execution(application_id: str, execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBatchJobExecutionResponse, GetBatchJobExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a specific batch job execution for a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_batch_job_execution("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBatchJobExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchJobExecutionErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_batch_job_execution(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBatchJobExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchJobExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The identifier of the application. |
| <code>execution_id</code> | <code>str</code> | The unique identifier of the batch job execution. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetBatchJobExecutionResponse](amazon_mainframe_modernization/models/get_batch_job_execution_response.py), [GetBatchJobExecutionErrorBody](amazon_mainframe_modernization/errors/get_batch_job_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBatchJobExecutionResponse](amazon_mainframe_modernization/models/get_batch_job_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBatchJobExecutionErrorBody](amazon_mainframe_modernization/errors/get_batch_job_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_set_details(application_id: str, data_set_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSetDetailsResponse, GetDataSetDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a specific data set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_data_set_details("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetDetailsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_data_set_details(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application that this data set is associated with. |
| <code>data_set_name</code> | <code>str</code> | The name of the data set. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetDataSetDetailsResponse](amazon_mainframe_modernization/models/get_data_set_details_response.py), [GetDataSetDetailsErrorBody](amazon_mainframe_modernization/errors/get_data_set_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSetDetailsResponse](amazon_mainframe_modernization/models/get_data_set_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSetDetailsErrorBody](amazon_mainframe_modernization/errors/get_data_set_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_mainframe_modernization/models/service_unavailable_exception.py)</code> |
| 504 | <code>[ExecutionTimeoutException](amazon_mainframe_modernization/models/execution_timeout_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_set_import_task(application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSetImportTaskResponse, GetDataSetImportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of a data set import task initiated with the CreateDataSetImportTask operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_data_set_import_task("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetImportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetImportTaskErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_data_set_import_task(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetImportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetImportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The application identifier. |
| <code>task_id</code> | <code>str</code> | The task identifier returned by the CreateDataSetImportTask operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetDataSetImportTaskResponse](amazon_mainframe_modernization/models/get_data_set_import_task_response.py), [GetDataSetImportTaskErrorBody](amazon_mainframe_modernization/errors/get_data_set_import_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSetImportTaskResponse](amazon_mainframe_modernization/models/get_data_set_import_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSetImportTaskErrorBody](amazon_mainframe_modernization/errors/get_data_set_import_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment(deployment_id: str, application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets details of a specific deployment with a given deployment identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deployment_id</code> | <code>str</code> | The unique identifier for the deployment. |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetDeploymentResponse](amazon_mainframe_modernization/models/get_deployment_response.py), [GetDeploymentErrorBody](amazon_mainframe_modernization/errors/get_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeploymentResponse](amazon_mainframe_modernization/models/get_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentErrorBody](amazon_mainframe_modernization/errors/get_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_versions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListApplicationVersionsResponse, ListApplicationVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the application versions for a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_application_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationVersionsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_application_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of application versions to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListApplicationVersionsResponse](amazon_mainframe_modernization/models/list_application_versions_response.py), [ListApplicationVersionsErrorBody](amazon_mainframe_modernization/errors/list_application_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListApplicationVersionsResponse](amazon_mainframe_modernization/models/list_application_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListApplicationVersionsErrorBody](amazon_mainframe_modernization/errors/list_application_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(*, next_token: str | None = None, max_results: int | None = None, names: list[str] | None = None, environment_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the applications associated with a specific Amazon Web Services account. You can provide the unique identifier of a specific runtime environment in a query parameter to see all applications associated with that environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token to control the number of applications displayed in the list.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of applications to return.<br>**Default**: <code>None</code> |
| <code>names</code> | <code>list&#91;str&#93; \| None</code> | The names of the applications.<br>**Default**: <code>None</code> |
| <code>environment_id</code> | <code>str \| None</code> | The unique identifier of the runtime environment where the applications are deployed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListApplicationsResponse](amazon_mainframe_modernization/models/list_applications_response.py), [ListApplicationsErrorBody](amazon_mainframe_modernization/errors/list_applications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListApplicationsResponse](amazon_mainframe_modernization/models/list_applications_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListApplicationsErrorBody](amazon_mainframe_modernization/errors/list_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_batch_job_definitions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, prefix: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBatchJobDefinitionsResponse, ListBatchJobDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the available batch job definitions based on the batch job resources uploaded during the application creation. You can use the batch job definitions in the list to start a batch job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_batch_job_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobDefinitionsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_batch_job_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The identifier of the application. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of batch job definitions to return.<br>**Default**: <code>None</code> |
| <code>prefix</code> | <code>str \| None</code> | If the batch job definition is a FileBatchJobDefinition, the prefix allows you to search on the file names of FileBatchJobDefinitions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListBatchJobDefinitionsResponse](amazon_mainframe_modernization/models/list_batch_job_definitions_response.py), [ListBatchJobDefinitionsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBatchJobDefinitionsResponse](amazon_mainframe_modernization/models/list_batch_job_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBatchJobDefinitionsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_batch_job_executions(application_id: str, *, next_token: str | None = None, max_results: int | None = None, execution_ids: list[str] | None = None, job_name: str | None = None, status: str | None = None, started_after: RFC3339DateTime | None = None, started_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBatchJobExecutionsResponse, ListBatchJobExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists historical, current, and scheduled batch job executions for a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_batch_job_executions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobExecutionsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_batch_job_executions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token to control the number of batch job executions displayed in the list.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of batch job executions to return.<br>**Default**: <code>None</code> |
| <code>execution_ids</code> | <code>list&#91;str&#93; \| None</code> | The unique identifier of each batch job execution.<br>**Default**: <code>None</code> |
| <code>job_name</code> | <code>str \| None</code> | The name of each batch job execution.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>str \| None</code> | The status of the batch job executions.<br>**Default**: <code>None</code> |
| <code>started_after</code> | <code>RFC3339DateTime \| None</code> | The time after which the batch job executions started.<br>**Default**: <code>None</code> |
| <code>started_before</code> | <code>RFC3339DateTime \| None</code> | The time before the batch job executions started.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListBatchJobExecutionsResponse](amazon_mainframe_modernization/models/list_batch_job_executions_response.py), [ListBatchJobExecutionsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBatchJobExecutionsResponse](amazon_mainframe_modernization/models/list_batch_job_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBatchJobExecutionsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_set_import_history(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSetImportHistoryResponse, ListDataSetImportHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the data set imports for the specified application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_data_set_import_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetImportHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetImportHistoryErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_data_set_import_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetImportHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetImportHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListDataSetImportHistoryResponse](amazon_mainframe_modernization/models/list_data_set_import_history_response.py), [ListDataSetImportHistoryErrorBody](amazon_mainframe_modernization/errors/list_data_set_import_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSetImportHistoryResponse](amazon_mainframe_modernization/models/list_data_set_import_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSetImportHistoryErrorBody](amazon_mainframe_modernization/errors/list_data_set_import_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_sets(application_id: str, *, next_token: str | None = None, max_results: int | None = None, prefix: str | None = None, name_filter: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSetsResponse, ListDataSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the data sets imported for a specific application. In Amazon Web Services Mainframe Modernization, data sets are associated with applications deployed on runtime environments. This is known as importing data sets. Currently, Amazon Web Services Mainframe Modernization can import data sets into catalogs using CreateDataSetImportTask.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_data_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_data_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application for which you want to list the associated data sets. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects to return.<br>**Default**: <code>None</code> |
| <code>prefix</code> | <code>str \| None</code> | The prefix of the data set name, which you can use to filter the list of data sets.<br>**Default**: <code>None</code> |
| <code>name_filter</code> | <code>str \| None</code> | Filter dataset name matching the specified pattern. Can use * and % as wild cards.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListDataSetsResponse](amazon_mainframe_modernization/models/list_data_sets_response.py), [ListDataSetsErrorBody](amazon_mainframe_modernization/errors/list_data_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSetsResponse](amazon_mainframe_modernization/models/list_data_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSetsErrorBody](amazon_mainframe_modernization/errors/list_data_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_mainframe_modernization/models/service_unavailable_exception.py)</code> |
| 504 | <code>[ExecutionTimeoutException](amazon_mainframe_modernization/models/execution_timeout_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployments(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all deployments of a specific application. A deployment is a combination of a specific application and a specific version of that application. Each deployment is mapped to a particular application version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeploymentsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The application identifier. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListDeploymentsResponse](amazon_mainframe_modernization/models/list_deployments_response.py), [ListDeploymentsErrorBody](amazon_mainframe_modernization/errors/list_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDeploymentsResponse](amazon_mainframe_modernization/models/list_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDeploymentsErrorBody](amazon_mainframe_modernization/errors/list_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an application that is currently stopped.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.start_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.start_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to start. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [StartApplicationErrorBody](amazon_mainframe_modernization/errors/start_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartApplicationErrorBody](amazon_mainframe_modernization/errors/start_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_batch_job(application_id: str, *, body: ApplicationsBatchJobRequest | ApplicationsBatchJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartBatchJobResponse, StartBatchJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a batch job and returns the unique identifier of this execution of the batch job. The associated application must be running in order to start the batch job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.start_batch_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartBatchJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBatchJobErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.start_batch_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartBatchJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBatchJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application associated with this batch job. |
| <code>body</code> | <code>[ApplicationsBatchJobRequest](amazon_mainframe_modernization/models/applications_batch_job_request.py) \| [ApplicationsBatchJobRequestDict](amazon_mainframe_modernization/models/applications_batch_job_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[StartBatchJobResponse](amazon_mainframe_modernization/models/start_batch_job_response.py), [StartBatchJobErrorBody](amazon_mainframe_modernization/errors/start_batch_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartBatchJobResponse](amazon_mainframe_modernization/models/start_batch_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartBatchJobErrorBody](amazon_mainframe_modernization/errors/start_batch_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_application(application_id: str, *, body: ApplicationsStopRequest | ApplicationsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a running application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.stop_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.stop_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to stop. |
| <code>body</code> | <code>[ApplicationsStopRequest](amazon_mainframe_modernization/models/applications_stop_request.py) \| [ApplicationsStopRequestDict](amazon_mainframe_modernization/models/applications_stop_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [StopApplicationErrorBody](amazon_mainframe_modernization/errors/stop_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopApplicationErrorBody](amazon_mainframe_modernization/errors/stop_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(application_id: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an application and creates a new version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to update. |
| <code>body</code> | <code>[ApplicationsRequestUpdateApplication](amazon_mainframe_modernization/models/applications_request_update_application.py) \| [ApplicationsRequestUpdateApplicationDict](amazon_mainframe_modernization/models/applications_request_update_application.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[UpdateApplicationResponse](amazon_mainframe_modernization/models/update_application_response.py), [UpdateApplicationErrorBody](amazon_mainframe_modernization/errors/update_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateApplicationResponse](amazon_mainframe_modernization/models/update_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApplicationErrorBody](amazon_mainframe_modernization/errors/update_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EngineVersions

> Source: [EngineVersions](amazon_mainframe_modernization/apis/engine_versions.py)

<details>
<summary><code>def list_engine_versions(*, engine_type: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEngineVersionsResponse, ListEngineVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the available engine versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.engine_versions.with_raw_response.list_engine_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEngineVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEngineVersionsErrorBody
```

**Async**

```python
result = await async_client.engine_versions.with_raw_response.list_engine_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEngineVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEngineVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>engine_type</code> | <code>str \| None</code> | The type of target platform.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListEngineVersionsResponse](amazon_mainframe_modernization/models/list_engine_versions_response.py), [ListEngineVersionsErrorBody](amazon_mainframe_modernization/errors/list_engine_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEngineVersionsResponse](amazon_mainframe_modernization/models/list_engine_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEngineVersionsErrorBody](amazon_mainframe_modernization/errors/list_engine_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Environments

> Source: [Environments](amazon_mainframe_modernization/apis/environments.py)

<details>
<summary><code>def create_environment(*, body: EnvironmentsRequest | EnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEnvironmentResponse, CreateEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a runtime environment for a given runtime engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.create_environment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.create_environment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EnvironmentsRequest](amazon_mainframe_modernization/models/environments_request.py) \| [EnvironmentsRequestDict](amazon_mainframe_modernization/models/environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[CreateEnvironmentResponse](amazon_mainframe_modernization/models/create_environment_response.py), [CreateEnvironmentErrorBody](amazon_mainframe_modernization/errors/create_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEnvironmentResponse](amazon_mainframe_modernization/models/create_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEnvironmentErrorBody](amazon_mainframe_modernization/errors/create_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application_from_environment2(application_id: str, environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteApplicationFromEnvironment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific application from the specific runtime environment where it was previously deployed. You cannot delete a runtime environment using DeleteEnvironment if any application has ever been deployed to it. This API removes the association of the application with the runtime environment so you can delete the environment smoothly.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.delete_application_from_environment2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationFromEnvironment2ErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.delete_application_from_environment2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationFromEnvironment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application you want to delete. |
| <code>environment_id</code> | <code>str</code> | The unique identifier of the runtime environment where the application was previously deployed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteApplicationFromEnvironment2ErrorBody](amazon_mainframe_modernization/errors/delete_application_from_environment2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApplicationFromEnvironment2ErrorBody](amazon_mainframe_modernization/errors/delete_application_from_environment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment(environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific runtime environment. The environment cannot contain deployed applications. If it does, you must delete those applications before you delete the environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.delete_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.delete_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>environment_id</code> | <code>str</code> | The unique identifier of the runtime environment you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteEnvironmentErrorBody](amazon_mainframe_modernization/errors/delete_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentErrorBody](amazon_mainframe_modernization/errors/delete_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment(environment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentResponse, GetEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a specific runtime environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.get_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.get_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>environment_id</code> | <code>str</code> | The unique identifier of the runtime environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetEnvironmentResponse](amazon_mainframe_modernization/models/get_environment_response.py), [GetEnvironmentErrorBody](amazon_mainframe_modernization/errors/get_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentResponse](amazon_mainframe_modernization/models/get_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentErrorBody](amazon_mainframe_modernization/errors/get_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environments(*, next_token: str | None = None, max_results: int | None = None, names: list[str] | None = None, engine_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentsResponse, ListEnvironmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the runtime environments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.list_environments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentsErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.list_environments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token to control the number of runtime environments displayed in the list.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of runtime environments to return.<br>**Default**: <code>None</code> |
| <code>names</code> | <code>list&#91;str&#93; \| None</code> | The names of the runtime environments. Must be unique within the account.<br>**Default**: <code>None</code> |
| <code>engine_type</code> | <code>str \| None</code> | The engine type for the runtime environment.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListEnvironmentsResponse](amazon_mainframe_modernization/models/list_environments_response.py), [ListEnvironmentsErrorBody](amazon_mainframe_modernization/errors/list_environments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentsResponse](amazon_mainframe_modernization/models/list_environments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentsErrorBody](amazon_mainframe_modernization/errors/list_environments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment(environment_id: str, *, body: EnvironmentsRequestUpdateEnvironment | EnvironmentsRequestUpdateEnvironmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEnvironmentResponse, UpdateEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration details for a specific runtime environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.update_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.update_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>environment_id</code> | <code>str</code> | The unique identifier of the runtime environment that you want to update. |
| <code>body</code> | <code>[EnvironmentsRequestUpdateEnvironment](amazon_mainframe_modernization/models/environments_request_update_environment.py) \| [EnvironmentsRequestUpdateEnvironmentDict](amazon_mainframe_modernization/models/environments_request_update_environment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[UpdateEnvironmentResponse](amazon_mainframe_modernization/models/update_environment_response.py), [UpdateEnvironmentErrorBody](amazon_mainframe_modernization/errors/update_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEnvironmentResponse](amazon_mainframe_modernization/models/update_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEnvironmentErrorBody](amazon_mainframe_modernization/errors/update_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_mainframe_modernization/apis/operations.py)

<details>
<summary><code>def create_data_set_export_task(application_id: str, *, body: ApplicationsDatasetExportTaskRequest | ApplicationsDatasetExportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataSetExportTaskResponse, CreateDataSetExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a data set export task for a specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_data_set_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetExportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetExportTaskErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_data_set_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSetExportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSetExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application for which you want to export data sets. |
| <code>body</code> | <code>[ApplicationsDatasetExportTaskRequest](amazon_mainframe_modernization/models/applications_dataset_export_task_request.py) \| [ApplicationsDatasetExportTaskRequestDict](amazon_mainframe_modernization/models/applications_dataset_export_task_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[CreateDataSetExportTaskResponse](amazon_mainframe_modernization/models/create_data_set_export_task_response.py), [CreateDataSetExportTaskErrorBody](amazon_mainframe_modernization/errors/create_data_set_export_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataSetExportTaskResponse](amazon_mainframe_modernization/models/create_data_set_export_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataSetExportTaskErrorBody](amazon_mainframe_modernization/errors/create_data_set_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_set_export_task(application_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSetExportTaskResponse, GetDataSetExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of a data set import task initiated with the CreateDataSetExportTask operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_data_set_export_task("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetExportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetExportTaskErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_data_set_export_task(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSetExportTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSetExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The application identifier. |
| <code>task_id</code> | <code>str</code> | The task identifier returned by the CreateDataSetExportTask operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetDataSetExportTaskResponse](amazon_mainframe_modernization/models/get_data_set_export_task_response.py), [GetDataSetExportTaskErrorBody](amazon_mainframe_modernization/errors/get_data_set_export_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSetExportTaskResponse](amazon_mainframe_modernization/models/get_data_set_export_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSetExportTaskErrorBody](amazon_mainframe_modernization/errors/get_data_set_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_batch_job_restart_points(application_id: str, execution_id: str, *, auth_secrets_manager_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBatchJobRestartPointsResponse, ListBatchJobRestartPointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the job steps for a JCL file to restart a batch job. This is only applicable for Micro Focus engine with versions 8.0.6 and above.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_batch_job_restart_points("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobRestartPointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobRestartPointsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_batch_job_restart_points(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchJobRestartPointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchJobRestartPointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>execution_id</code> | <code>str</code> | The unique identifier of the batch job execution. |
| <code>auth_secrets_manager_arn</code> | <code>str \| None</code> | The Amazon Web Services Secrets Manager containing user's credentials for authentication and authorization for List Batch Job Restart Points operation.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListBatchJobRestartPointsResponse](amazon_mainframe_modernization/models/list_batch_job_restart_points_response.py), [ListBatchJobRestartPointsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_restart_points_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBatchJobRestartPointsResponse](amazon_mainframe_modernization/models/list_batch_job_restart_points_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBatchJobRestartPointsErrorBody](amazon_mainframe_modernization/errors/list_batch_job_restart_points_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_mainframe_modernization/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_set_export_history(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSetExportHistoryResponse, ListDataSetExportHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the data set exports for the specified application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_data_set_export_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetExportHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetExportHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_data_set_export_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSetExportHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSetExportHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the application. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token returned from a previous call to this operation. This specifies the next item to return. To return to the beginning of the list, exclude this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListDataSetExportHistoryResponse](amazon_mainframe_modernization/models/list_data_set_export_history_response.py), [ListDataSetExportHistoryErrorBody](amazon_mainframe_modernization/errors/list_data_set_export_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSetExportHistoryResponse](amazon_mainframe_modernization/models/list_data_set_export_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSetExportHistoryErrorBody](amazon_mainframe_modernization/errors/list_data_set_export_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SignedBiUrl

> Source: [SignedBiUrl](amazon_mainframe_modernization/apis/signed_bi_url.py)

<details>
<summary><code>def get_signed_bluinsights_url(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSignedBluinsightsUrlResponse, GetSignedBluinsightsUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a single sign-on URL that can be used to connect to AWS Blu Insights.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signed_bi_url.with_raw_response.get_signed_bluinsights_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignedBluinsightsUrlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignedBluinsightsUrlErrorBody
```

**Async**

```python
result = await async_client.signed_bi_url.with_raw_response.get_signed_bluinsights_url()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSignedBluinsightsUrlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSignedBluinsightsUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[GetSignedBluinsightsUrlResponse](amazon_mainframe_modernization/models/get_signed_bluinsights_url_response.py), [GetSignedBluinsightsUrlErrorBody](amazon_mainframe_modernization/errors/get_signed_bluinsights_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSignedBluinsightsUrlResponse](amazon_mainframe_modernization/models/get_signed_bluinsights_url_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSignedBluinsightsUrlErrorBody](amazon_mainframe_modernization/errors/get_signed_bluinsights_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_mainframe_modernization/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;[ListTagsForResourceResponse](amazon_mainframe_modernization/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_mainframe_modernization/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_mainframe_modernization/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_mainframe_modernization/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_mainframe_modernization/models/tags_request.py) \| [TagsRequestDict](amazon_mainframe_modernization/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_mainframe_modernization/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_mainframe_modernization/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_mainframe_modernization/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The keys of the tags to remove. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_mainframe_modernization/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_mainframe_modernization/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_mainframe_modernization/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_mainframe_modernization/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_mainframe_modernization/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_mainframe_modernization/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_mainframe_modernization/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_mainframe_modernization/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_mainframe_modernization/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_mainframe_modernization/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

