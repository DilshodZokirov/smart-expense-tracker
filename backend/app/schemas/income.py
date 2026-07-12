from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class IncomeCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=255
    )

    amount: Decimal = Field(
        ...,
        gt=0
    )

    currency: str = Field(
        default="UZS",
        min_length=3,
        max_length=3
    )

    income_date: date

    category_id: int


class IncomeUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    description: str | None = None

    amount: Decimal | None = Field(
        default=None,
        gt=0
    )

    currency: str | None = Field(
        default=None,
        min_length=3,
        max_length=3
    )

    income_date: date | None = None

    category_id: int | None = None


class IncomeResponse(BaseModel):
    id: int
    title: str
    description: str | None
    amount: Decimal
    currency: str
    income_date: date
    category_id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
