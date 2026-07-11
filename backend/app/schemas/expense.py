from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict


class ExpenseCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    amount: Decimal = Field(
        ...,
        gt=0,
        description="Expense amount must be greater than zero."
    )

    category_id: int


class ExpenseUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    amount: float | None = Field(
        default=None,
        gt=0
    )

    category_id: int | None = None


class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category_id: int
    user_id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
