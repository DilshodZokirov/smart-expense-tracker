from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.dependencies.auth import get_current_user
from app.dependencies.services import get_expense_service
from app.models.user import User
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseUpdate,
)
from app.services.expense_service import ExpenseService

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"],
)


@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Expense",
)
def create_expense(
        expense: ExpenseCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        expense_service: ExpenseService = Depends(get_expense_service),
):
    return expense_service.create_expense(
        db,
        expense,
        current_user.id,
    )


@router.get(
    "/",
    response_model=list[ExpenseResponse],
    summary="Get User Expenses",
)
def get_expenses(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        expense_service: ExpenseService = Depends(get_expense_service),
):
    return expense_service.get_user_expenses(
        db,
        current_user.id,
    )


@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse,
    summary="Get Expense By ID",
)
def get_expense(
        expense_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        expense_service: ExpenseService = Depends(get_expense_service),
):
    return expense_service.get_expense(
        db,
        expense_id,
        current_user.id,
    )


@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse,
    summary="Update Expense",
)
def update_expense(
        expense_id: int,
        data: ExpenseUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        expense_service: ExpenseService = Depends(get_expense_service),
):
    return expense_service.update_expense(
        db,
        expense_id,
        data,
        current_user.id,
    )


@router.delete(
    "/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete Expense",
)
def delete_expense(
        expense_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
        expense_service: ExpenseService = Depends(get_expense_service),
):
    expense_service.delete_expense(
        db,
        expense_id,
        current_user.id,
    )
