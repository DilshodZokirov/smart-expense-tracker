from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel
from app.models.mixins import OwnershipMixin


class IncomeCategory(
    BaseModel,
    OwnershipMixin
):
    __tablename__ = "income_categories"

    name = Column(
        String(50),
        nullable=False
    )

    incomes = relationship(
        "Income",
        back_populates="category",
        cascade="all, delete-orphan"
    )
    owner = relationship(
        "User",
        back_populates="income_categories"
    )
