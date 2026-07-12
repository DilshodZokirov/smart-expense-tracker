from decimal import Decimal

from pydantic import BaseModel


class CategoryStat(BaseModel):
    category_name: str
    total_amount: Decimal


class DashboardResponse(BaseModel):
    total_expense: float
    total_income: float
    balance: float

    this_month_expense: float
    this_month_income: float

    expense_count: int

    top_category: str | None
