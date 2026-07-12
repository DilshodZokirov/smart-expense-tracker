from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.base_repository import BaseRepository


class CategoryRepository(BaseRepository[Category]):

    def __init__(self):
        super().__init__(Category)

    def get_by_user(
            self,
            db: Session,
            user_id: int
    ) -> list[Category]:
        stmt = select(Category).where(
            Category.user_id == user_id
        )

        return db.execute(stmt).scalars().all()

    def get_user_category(
            self,
            db: Session,
            category_id: int,
            user_id: int
    ) -> Category | None:
        stmt = select(Category).where(
            Category.id == category_id,
            Category.user_id == user_id
        )

        return db.execute(stmt).scalar_one_or_none()

    def get_by_name(
            self,
            db: Session,
            name: str,
            user_id: int
    ) -> Category | None:
        stmt = select(Category).where(
            Category.name == name,
            Category.user_id == user_id
        )

        return db.execute(stmt).scalar_one_or_none()
