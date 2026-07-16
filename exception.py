from fastapi import HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.requests import Request
from sevice import create_response

def register_exception_handlers(app):
    @app.exception_handler(HTTPException)
    def handle_http_exception(exc: HTTPException, request: Request):
        error_name = "Not Found" if exc.status_code == status.HTTP_404_NOT_FOUND else "Bad Request"
        return create_response(
            status_code=exc.status_code,
            message=exc.detail,
            error=error_name,
            data=None,
            path=request.url.path
        )

    @app.exception_handler(Exception)
    def handle_general_exception(exc: Exception, request: Request):
        return create_response(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message=str(exc),
            error="Internal Server Error",
            data=None,
            path=request.url.path
        )

    @app.exception_handler(RequestValidationError)
    def handle_request_validation_error(exc: RequestValidationError, request: Request):
        return create_response(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            message="Validation Error",
            error="Request Validation Error",
            data=None,
            path=request.url.path
        )
    
