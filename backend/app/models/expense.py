from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    ForeignKey
)
from sqlalchemy.orm import relationship
from app.models.base_model import BaseModel
from app.models.mixins import (
    OwnershipMixin,
)


class Expense(
    BaseModel,
    OwnershipMixin,

):
    __tablename__ = "expenses"

    title = Column(String(100), nullable=False)

    description = Column(String(255), nullable=True)

    expense_date = Column(
        Date,
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id", ondelete="CASCADE"),
        nullable=False
    )

    owner = relationship(
        "User",
        back_populates="expenses"
    )

    category = relationship(
        "Category",
        back_populates="expenses"
    )
