from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.models import Category
from app.models.expense import Expense
from app.repositories.base_repository import BaseRepository


class ExpenseRepository(BaseRepository[Expense]):

    def __init__(self):
        super().__init__(Expense)

    def get_by_user(
            self,
            db: Session,
            user_id: int
    ):
        stmt = select(Expense).where(
            Expense.user_id == user_id
        )

        return db.execute(stmt).scalars().all()

    def get_user_expense(
            self,
            db: Session,
            expense_id: int,
            user_id: int
    ):
        stmt = select(Expense).where(
            Expense.id == expense_id,
            Expense.user_id == user_id
        )

        return db.execute(stmt).scalar_one_or_none()

    def get_total_expense(
            self,
            db: Session,
            user_id: int
    ):
        stmt = (
            select(
                func.coalesce(
                    func.sum(Expense.amount),
                    0
                )
            )
            .where(
                Expense.user_id == user_id
            )
        )

        return db.execute(stmt).scalar_one()

    def get_monthly_expense(
            self,
            db: Session,
            user_id: int
    ):
        now = datetime.today()

        stmt = (
            select(
                func.coalesce(
                    func.sum(Expense.amount),
                    0
                )
            )
            .where(
                Expense.user_id == user_id,
                func.extract("year", Expense.expense_date) == now.year,
                func.extract("month", Expense.expense_date) == now.month,
            )
        )

        return db.execute(stmt).scalar_one()

    def get_category_statistics(
            self,
            db: Session,
            user_id: int
    ):
        stmt = (
            select(
                Category.name,
                func.sum(Expense.amount)
            )
            .join(
                Category,
                Expense.category_id == Category.id
            )
            .where(
                Expense.user_id == user_id
            )
            .group_by(
                Category.name
            )
            .order_by(
                func.sum(Expense.amount).desc()
            )
        )

        return db.execute(stmt).all()
