from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.income_category import (
    IncomeCategoryCreate,
    IncomeCategoryUpdate,
    IncomeCategoryResponse
)
from app.services.income_category_service import (
    IncomeCategoryService
)

router = APIRouter(
    prefix="/income-categories",
    tags=["Income Categories"]
)

income_category_service = IncomeCategoryService()


@router.post(
    "/",
    response_model=IncomeCategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_income_category(
        data: IncomeCategoryCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return income_category_service.create_category(
        db,
        data,
        current_user.id
    )


@router.get(
    "/",
    response_model=list[IncomeCategoryResponse]
)
def get_income_categories(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return income_category_service.get_categories(
        db,
        current_user.id
    )


@router.get(
    "/{category_id}",
    response_model=IncomeCategoryResponse
)
def get_income_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    category = income_category_service.get_category(
        db,
        category_id,
        current_user.id
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income category not found."
        )

    return category


@router.put(
    "/{category_id}",
    response_model=IncomeCategoryResponse
)
def update_income_category(
        category_id: int,
        data: IncomeCategoryUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    category = income_category_service.update_category(
        db,
        category_id,
        data,
        current_user.id
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income category not found."
        )

    return category


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_income_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    deleted = income_category_service.delete_category(
        db,
        category_id,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income category not found."
        )
