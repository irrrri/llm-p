class AppError(Exception):
    status_code = 400

    def __init__(self, message: str, **meta: object) -> None:
        self.message = message
        self.meta = meta
        super().__init__(message)


class ConflictError(AppError):
    status_code = 409


class UnauthorizedError(AppError):
    status_code = 401


class ForbiddenError(AppError):
    status_code = 403


class NotFoundError(AppError):
    status_code = 404


class ExternalServiceError(AppError):
    status_code = 503
