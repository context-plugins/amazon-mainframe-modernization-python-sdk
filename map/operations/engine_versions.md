<!-- Generated file — do not edit; regenerated with the SDK. -->

# EngineVersions — operations

Accessor: `client.engine_versions` · Source: `amazon_mainframe_modernization/apis/engine_versions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.engine_versions.list_engine_versions

- **Route**: `GET /engine-versions`
- **Auth**: `sigv4`
- **Signature**: `def list_engine_versions(*, engine_type: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `engine_type` — query `engineType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEngineVersionsResponse`
- **Returns (raw)**: `ApiResult[ListEngineVersionsResponse, ListEngineVersionsErrorBody]`
- **Error**: `ListEngineVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEngineVersionsResponse` | `amazon_mainframe_modernization/models/list_engine_versions_response.py` |
| `ListEngineVersionsErrorBody` | `amazon_mainframe_modernization/errors/list_engine_versions_error.py` |
| `ValidationException` | `amazon_mainframe_modernization/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_mainframe_modernization/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_mainframe_modernization/models/throttling_exception.py` |
| `InternalServerException` | `amazon_mainframe_modernization/models/internal_server_exception.py` |

