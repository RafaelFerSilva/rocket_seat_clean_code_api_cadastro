from src.views.http_types.http_response import HttpResponse
from .error_types.http_not_found import HttpNotFoundError
from .error_types.http_bad_request import HttpBadRequest
from .error_types.http_unprocessable_entity import HttpUnprocessableEntityError

def handle_error(error: Exception):
    if isinstance(error, (HttpNotFoundError, HttpBadRequest, HttpUnprocessableEntityError)):
        return HttpResponse(
            status_code=error.status_code,
            body={
                "errors": [{
                    "title": error.name,
                    "detail": error.message
                }]
            }
        )

    return HttpResponse(
            status_code=500,
            body={
                "errors": [{
                    "title": "Server error",
                    "detail": str(error)
                }]
            }
        )
