from src.views.http_types.http_response import HttpResponse
from .error_types.http_not_found import HttpNotFoundError
from .error_types.http_bad_request import HttpBadRequest

def handle_error(error: Exception):
    if isinstance(error, (HttpNotFoundError, HttpBadRequest)):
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
            status_code=error.status_code,
            body={
                "errors": [{
                    "title": "Server error",
                    "detail": str(error)
                }]
            }
        )
