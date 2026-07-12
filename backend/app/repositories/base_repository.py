from typing import Generic, TypeVar, Type
from sqlalchemy import func
from sqlalchemy import select
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    def create(self, db: Session, obj: ModelType) -> ModelType:
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def get_by_id(self, db: Session, obj_id: int):
        stmt = select(self.model).where(self.model.id == obj_id)
        return db.execute(stmt).scalar_one_or_none()

    def get_all(self, db: Session):
        stmt = select(self.model)
        return db.execute(stmt).scalars().all()

    def update(self, db: Session, obj: ModelType) -> ModelType:
        db.commit()
        db.refresh(obj)
        return obj

    def delete(self, db: Session, obj: ModelType):
        db.delete(obj)
        db.commit()

    def get_by_field(
            self,
            db: Session,
            field: str,
            value
    ):
        stmt = select(self.model).where(
            getattr(self.model, field) == value
        )

        return db.execute(stmt).scalar_one_or_none()

    def count(
            self,
            db: Session
    ) -> int:
        stmt = select(
            func.count()
        ).select_from(
            self.model
        )

        return db.execute(stmt).scalar_one()

    def exists(
            self,
            db: Session,
            obj_id: int
    ) -> bool:
        return self.get_by_id(
            db,
            obj_id
        ) is not None

    def get_paginated(
            self,
            db: Session,
            skip: int,
            limit: int
    ):
        stmt = (
            select(self.model)
            .offset(skip)
            .limit(limit)
        )

        return db.execute(stmt).scalars().all()
