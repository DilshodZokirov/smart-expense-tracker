from sqlalchemy.orm import Session

from app.repositories.expense_repository import ExpenseRepository
from app.schemas.dashboard import (
    DashboardResponse,
    CategoryStat
)


class DashboardService:

    def __init__(self):
        self.expense_repository = ExpenseRepository()

    def get_summary(
            self,
            db: Session,
            user_id: int
    ) -> DashboardResponse:
        total = self.expense_repository.get_total_expense(
            db,
            user_id
        )

        monthly = self.expense_repository.get_monthly_expense(
            db,
            user_id
        )

        category_rows = self.expense_repository.get_category_statistics(
            db,
            user_id
        )

        categories = [
            CategoryStat(
                category_name=name,
                total_amount=amount
            )
            for name, amount in category_rows
        ]

        top_category = (
            categories[0].category_name
            if categories
            else None
        )

        return DashboardResponse(
            total_expense=total,
            monthly_expense=monthly,
            top_category=top_category,
            categories=categories
        )
