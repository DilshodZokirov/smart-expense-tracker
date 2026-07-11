from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository
from app.schemas.expense import ExpenseCreate


class ExpenseService:

    def __init__(self):
        self.repository = ExpenseRepository()

    def create_expense(self, db: Session, expense: ExpenseCreate):
        new_expense = Expense(
            title=expense.title,
            description=expense.description,
            amount=expense.amount,
            currency=expense.currency,
            expense_date=expense.expense_date,
            category_id=expense.category_id,
            user_id=1
        )

        return self.repository.create(db, new_expense)

    def get_all_expenses(self, db: Session):
        return self.repository.get_all(db)
