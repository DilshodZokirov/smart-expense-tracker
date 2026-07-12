from app.db.database import Base
from app.models.mixins import (
    IdMixin,
    TimestampMixin,
)


class BaseModel(
    Base,
    IdMixin,
    TimestampMixin,
):
    __abstract__ = True
