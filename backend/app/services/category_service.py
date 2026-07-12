from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate
)
from app.services.base_service import BaseService


class CategoryService(BaseService[Category]):

    def __init__(self):
        super().__init__(CategoryRepository())

    def create_category(
            self,
            db: Session,
            data: CategoryCreate,
            user_id: int
    ) -> Category:

        if self.repository.get_by_name(db, data.name, user_id):
            raise ValueError("Category already exists")

        category = Category(
            name=data.name,
            user_id=user_id
        )

        try:
            return self.repository.create(db, category)

        except IntegrityError:
            db.rollback()
            raise

    def get_categories(
            self,
            db: Session,
            user_id: int
    ) -> list[Category]:

        return self.repository.get_by_user(
            db,
            user_id
        )

    def get_category(
            self,
            db: Session,
            category_id: int,
            user_id: int
    ) -> Category | None:

        return self.repository.get_user_category(
            db,
            category_id,
            user_id
        )

    def update_category(
            self,
            db: Session,
            category_id: int,
            data: CategoryUpdate,
            user_id: int
    ) -> Category | None:

        category = self.get_category(
            db,
            category_id,
            user_id
        )

        if category is None:
            return None

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(category, key, value)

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

        category = self.get_category(
            db,
            category_id,
            user_id
        )

        if category is None:
            return False

        self.repository.delete(
            db,
            category
        )

        return True
