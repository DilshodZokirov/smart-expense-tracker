from typing import Generic, TypeVar

from sqlalchemy.orm import Session

from app.repositories.base_repository import BaseRepository

ModelType = TypeVar("ModelType")


class BaseService(Generic[ModelType]):
    def __init__(self, repository: BaseRepository[ModelType]):
        self.repository = repository

    def get_by_id(
            self,
            db: Session,
            obj_id: int
    ) -> ModelType | None:
        return self.repository.get_by_id(
            db,
            obj_id
        )

    def get_all(
            self,
            db: Session
    ) -> list[ModelType]:
        return self.repository.get_all(db)

    def delete(
            self,
            db: Session,
            obj: ModelType
    ) -> None:
        self.repository.delete(
            db,
            obj
        )

    def count(
            self,
            db: Session
    ) -> int:
        return self.repository.count(db)

    def exists(
            self,
            db: Session,
            obj_id: int
    ) -> bool:
        return self.repository.exists(
            db,
            obj_id
        )
