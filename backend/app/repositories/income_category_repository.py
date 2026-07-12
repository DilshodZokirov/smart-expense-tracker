from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.income_category import IncomeCategory
from app.repositories.base_repository import BaseRepository


class IncomeCategoryRepository(
    BaseRepository[IncomeCategory]
):

    def __init__(self):
        super().__init__(IncomeCategory)

    def get_by_name(
            self,
            db: Session,
            name: str,
            user_id: int
    ) -> IncomeCategory | None:
        stmt = (
            select(IncomeCategory)
            .where(
                IncomeCategory.name == name,
                IncomeCategory.user_id == user_id
            )
        )

        return db.execute(stmt).scalar_one_or_none()

    def get_by_user(
            self,
            db: Session,
            user_id: int
    ) -> list[IncomeCategory]:
        stmt = (
            select(IncomeCategory)
            .where(
                IncomeCategory.user_id == user_id
            )
            .order_by(IncomeCategory.name)
        )

        return db.execute(stmt).scalars().all()

    def get_user_category(
            self,
            db: Session,
            category_id: int,
            user_id: int
    ) -> IncomeCategory | None:
        stmt = (
            select(IncomeCategory)
            .where(
                IncomeCategory.id == category_id,
                IncomeCategory.user_id == user_id
            )
        )

        return db.execute(stmt).scalar_one_or_none()
