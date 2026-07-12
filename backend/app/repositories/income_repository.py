from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.income import Income
from app.repositories.base_repository import BaseRepository


class IncomeRepository(BaseRepository[Income]):

    def __init__(self):
        super().__init__(Income)

    def get_by_user(
            self,
            db: Session,
            user_id: int
    ) -> list[Income]:
        stmt = (
            select(Income)
            .where(
                Income.user_id == user_id
            )
            .order_by(
                Income.income_date.desc()
            )
        )

        return db.execute(stmt).scalars().all()

    def get_user_income(
            self,
            db: Session,
            income_id: int,
            user_id: int
    ) -> Income | None:
        stmt = (
            select(Income)
            .where(
                Income.id == income_id,
                Income.user_id == user_id
            )
        )

        return db.execute(stmt).scalar_one_or_none()
