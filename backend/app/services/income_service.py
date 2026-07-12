from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.income import Income
from app.repositories.income_repository import IncomeRepository
from app.repositories.income_category_repository import IncomeCategoryRepository
from app.schemas.income import (
    IncomeCreate,
    IncomeUpdate
)
from app.services.base_service import BaseService


class IncomeService(BaseService):

    def __init__(self):
        super().__init__(IncomeRepository())
        self.category_repository = IncomeCategoryRepository()

    def create_income(
            self,
            db: Session,
            data: IncomeCreate,
            user_id: int
    ) -> Income:

        category = self.category_repository.get_user_category(
            db,
            data.category_id,
            user_id
        )

        if not category:
            raise ValueError(
                "Income category not found."
            )

        income = Income(
            title=data.title,
            description=data.description,
            amount=data.amount,
            currency=data.currency,
            income_date=data.income_date,
            category_id=data.category_id,
            user_id=user_id
        )

        try:
            return self.repository.create(
                db,
                income
            )

        except IntegrityError:
            db.rollback()
            raise

    def get_user_incomes(
            self,
            db: Session,
            user_id: int
    ) -> list[Income]:

        return self.repository.get_by_user(
            db,
            user_id
        )

    def get_income(
            self,
            db: Session,
            income_id: int,
            user_id: int
    ) -> Income | None:

        return self.repository.get_user_income(
            db,
            income_id,
            user_id
        )

    def update_income(
            self,
            db: Session,
            income_id: int,
            data: IncomeUpdate,
            user_id: int
    ) -> Income | None:

        income = self.repository.get_user_income(
            db,
            income_id,
            user_id
        )

        if not income:
            return None

        if (
                data.category_id is not None
        ):
            category = self.category_repository.get_user_category(
                db,
                data.category_id,
                user_id
            )

            if not category:
                raise ValueError(
                    "Income category not found."
                )

        update_data = data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                income,
                key,
                value
            )

        return self.repository.update(
            db,
            income
        )

    def delete_income(
            self,
            db: Session,
            income_id: int,
            user_id: int
    ) -> bool:

        income = self.repository.get_user_income(
            db,
            income_id,
            user_id
        )

        if not income:
            return False

        self.repository.delete(
            db,
            income
        )

        return True
