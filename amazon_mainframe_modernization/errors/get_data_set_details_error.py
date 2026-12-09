from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.execution_timeout_exception import ExecutionTimeoutException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

GetDataSetDetailsErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | ServiceUnavailableException
    | ExecutionTimeoutException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetDataSetDetailsError:
    def map(self, status_code: int, content: bytes) -> GetDataSetDetailsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case 504:
                return decode_json[ExecutionTimeoutException](content)
            case _:
                return RawError(status_code, content)


get_data_set_details_error_mapper: Final[ErrorMapper[GetDataSetDetailsErrorBody]] = _GetDataSetDetailsError()
