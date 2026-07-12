from sqlalchemy import (
    Column,
    String,
    UniqueConstraint
)

from app.models.base_model import BaseModel
from app.models.mixins import (
    OwnershipMixin,
)
from sqlalchemy.orm import relationship


class Category(
    BaseModel,
    OwnershipMixin
):
    __tablename__ = "categories"

    __table_args__ = (
        UniqueConstraint(
            "name",
            "user_id",
            name="unique_user_category"
        ),
    )

    name = Column(
        String(50),
        nullable=False
    )

    owner = relationship(
        "User",
        back_populates="categories"
    )

    expenses = relationship(
        "Expense",
        back_populates="category",
        cascade="all, delete-orphan"
    )
