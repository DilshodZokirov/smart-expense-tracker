from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session
from app.repositories.category_repository import CategoryRepository
from app.models.expense import Expense
from app.repositories.expense_repository import ExpenseRepository
from app.schemas.expense import ExpenseCreate


class ExpenseService:
    def __init__(self):
        self.repository = ExpenseRepository()
        self.category_repository = CategoryRepository()

    def create_expense(
            self,
            db: Session,
            data: ExpenseCreate,
            user_id: int
    ) -> Expense:
        category = self.category_repository.get_user_category(
            db,
            data.category_id,
            user_id
        )

        if not category:
            raise ValueError(
                "Category not found or does not belong to user"
            )
        expense = Expense(
            title=data.title,
            description=data.description,
            amount=data.amount,
            currency=data.currency,
            expense_date=data.expense_date,
            category_id=data.category_id,
            user_id=user_id,
        )

        return self.repository.create(db, expense)

    def get_all_expenses(
            self,
            db: Session,
    ) -> list[Expense]:
        return self.repository.get_all(db)

    def get_user_expenses(
            self,
            db: Session,
            user_id: int
    ):
        return self.repository.get_by_user(
            db,
            user_id
        )

    def get_expense(
            self,
            db: Session,
            expense_id: int,
            user_id: int
    ):
        return self.repository.get_user_expense(
            db,
            expense_id,
            user_id
        )

    def update_expense(
            self,
            db: Session,
            expense_id: int,
            data,
            user_id: int
    ):

        expense = self.repository.get_user_expense(
            db,
            expense_id,
            user_id
        )

        if not expense:
            return None

        update_data = data.model_dump(
            exclude_unset=True
        )

        if "category_id" in update_data:

            category = self.category_repository.get_user_category(
                db,
                update_data["category_id"],
                user_id
            )

            if not category:
                raise ValueError(
                    "Category not found or does not belong to user"
                )

        for key, value in data.model_dump(
                exclude_unset=True
        ).items():
            setattr(
                expense,
                key,
                value
            )

        return self.repository.update(
            db,
            expense
        )

    def delete_expense(
            self,
            db: Session,
            expense_id: int,
            user_id: int
    ):

        expense = self.repository.get_user_expense(
            db,
            expense_id,
            user_id
        )

        if not expense:
            return None

        self.repository.delete(
            db,
            expense
        )

        return True
