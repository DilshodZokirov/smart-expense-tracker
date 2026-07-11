from typing import Generic, TypeVar, Type

from sqlalchemy import select
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    def get_by_id(self, db: Session, obj_id: int):
        stmt = select(self.model).where(self.model.id == obj_id)
        return db.execute(stmt).scalar_one_or_none()

    def get_all(self, db: Session):
        stmt = select(self.model)
        return db.execute(stmt).scalars().all()

    def create(self, db: Session, obj):
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def delete(self, db: Session, obj):
        db.delete(obj)
        db.commit()
