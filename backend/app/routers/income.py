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
from app.schemas.income import (
    IncomeCreate,
    IncomeUpdate,
    IncomeResponse
)
from app.services.income_service import IncomeService

router = APIRouter(
    prefix="/incomes",
    tags=["Incomes"]
)

income_service = IncomeService()


@router.post(
    "/",
    response_model=IncomeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_income(
        data: IncomeCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return income_service.create_income(
        db,
        data,
        current_user.id
    )


@router.get(
    "/",
    response_model=list[IncomeResponse]
)
def get_incomes(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return income_service.get_user_incomes(
        db,
        current_user.id
    )


@router.get(
    "/{income_id}",
    response_model=IncomeResponse
)
def get_income(
        income_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    income = income_service.get_income(
        db,
        income_id,
        current_user.id
    )

    if not income:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found."
        )

    return income


@router.put(
    "/{income_id}",
    response_model=IncomeResponse
)
def update_income(
        income_id: int,
        data: IncomeUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    income = income_service.update_income(
        db,
        income_id,
        data,
        current_user.id
    )

    if not income:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found."
        )

    return income


@router.delete(
    "/{income_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_income(
        income_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    deleted = income_service.delete_income(
        db,
        income_id,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found."
        )
