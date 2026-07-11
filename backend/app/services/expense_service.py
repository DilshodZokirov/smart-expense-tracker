from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository
from app.schemas.expense import ExpenseCreate


class ExpenseService:
    def __init__(self):
        self.repository = ExpenseRepository()

    def create_expense(
            self,
            db: Session,
            data: ExpenseCreate,
            user_id: int,
    ) -> Expense:

        expense = Expense(
            title=data.title,
            description=data.description,
            amount=data.amount,
            currency=data.currency,
            expense_date=data.expense_date,
            category_id=data.category_id,
            user_id=user_id,
        )

        try:
            return self.repository.create(db, expense)

        except IntegrityError:
            db.rollback()
            raise

        except SQLAlchemyError:
            db.rollback()
            raise

    def get_all_expenses(
            self,
            db: Session,
    ) -> list[Expense]:
        return self.repository.get_all(db)
