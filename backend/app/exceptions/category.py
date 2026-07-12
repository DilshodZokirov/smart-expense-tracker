from fastapi import status

from app.exceptions.base import AppException


class CategoryNotFoundException(AppException):

    def __init__(self):
        super().__init__(
            message="Category not found.",
            status_code=status.HTTP_404_NOT_FOUND
        )


class CategoryAlreadyExistsException(AppException):

    def __init__(self):
        super().__init__(
            message="Category already exists.",
            status_code=status.HTTP_409_CONFLICT
        )