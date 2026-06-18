from fastapi import Request
from fastapi.responses import JSONResponse


class BusinessError(Exception):
    def __init__(self, code: str, message: str, details: dict = None, status_code: int = 400):
        self.code = code
        self.message = message
        self.details = details or {}
        self.status_code = status_code


class NotFoundError(BusinessError):
    def __init__(self, resource: str, id: int):
        super().__init__(
            code="NOT_FOUND",
            message=f"{resource} com id {id} não encontrado.",
            status_code=404,
        )


async def business_error_handler(request: Request, exc: BusinessError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.code, "message": exc.message, "details": exc.details},
    )
