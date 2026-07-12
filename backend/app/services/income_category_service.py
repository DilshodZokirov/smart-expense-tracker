from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.income_category import IncomeCategory
from app.repositories.income_category_repository import (
    IncomeCategoryRepository
)
from app.schemas.income_category import (
    IncomeCategoryCreate,
    IncomeCategoryUpdate
)
from app.services.base_service import BaseService


class IncomeCategoryService(BaseService):

    def __init__(self):
        super().__init__(
            IncomeCategoryRepository()
        )

    def create_category(
            self,
            db: Session,
            data: IncomeCategoryCreate,
            user_id: int
    ) -> IncomeCategory:

        existing_category = self.repository.get_by_name(
            db,
            data.name,
            user_id
        )

        if existing_category:
            raise ValueError(
                "Income category already exists."
            )

        category = IncomeCategory(
            name=data.name,
            user_id=user_id
        )

        try:
            return self.repository.create(
                db,
                category
            )

        except IntegrityError:
            db.rollback()
            raise

    def get_categories(
            self,
            db: Session,
            user_id: int
    ) -> list[IncomeCategory]:

        return self.repository.get_by_user(
            db,
            user_id
        )

    def get_category(
            self,
            db: Session,
            category_id: int,
            user_id: int
    ) -> IncomeCategory | None:

        return self.repository.get_user_category(
            db,
            category_id,
            user_id
        )

    def update_category(
            self,
            db: Session,
            category_id: int,
            data: IncomeCategoryUpdate,
            user_id: int
    ) -> IncomeCategory | None:

        category = self.repository.get_user_category(
            db,
            category_id,
            user_id
        )

        if not category:
            return None

        update_data = data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                category,
                key,
                value
            )

        return self.repository.update(
            db,
            category
        )

    def delete_category(
            self,
            db: Session,
            category_id: int,
            user_id: int
    ) -> bool:

        category = self.repository.get_user_category(
            db,
            category_id,
            user_id
        )

        if not category:
            return False

        self.repository.delete(
            db,
            category
        )

        return True
