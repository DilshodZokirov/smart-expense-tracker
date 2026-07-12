from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.dependencies.auth import get_current_user
from app.dependencies.services import get_category_service
from app.models.user import User
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)
from app.services.category_service import CategoryService

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Category",
)
def create_category(
        data: CategoryCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        category_service: CategoryService = Depends(get_category_service),
):
    return category_service.create_category(
        db,
        data,
        current_user.id,
    )


@router.get(
    "/",
    response_model=list[CategoryResponse],
    summary="Get User Categories",
)
def get_categories(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        category_service: CategoryService = Depends(get_category_service),
):
    return category_service.get_categories(
        db,
        current_user.id,
    )


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
    summary="Get Category By ID",
)
def get_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        category_service: CategoryService = Depends(get_category_service),
):
    return category_service.get_category(
        db,
        category_id,
        current_user.id,
    )


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
    summary="Update Category",
)
def update_category(
        category_id: int,
        data: CategoryUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        category_service: CategoryService = Depends(get_category_service),
):
    return category_service.update_category(
        db,
        category_id,
        data,
        current_user.id,
    )


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete Category",
)
def delete_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        category_service: CategoryService = Depends(get_category_service),
):
    category_service.delete_category(
        db,
        category_id,
        current_user.id,
    )
