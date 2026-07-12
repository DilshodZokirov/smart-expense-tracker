from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Date,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base_model import BaseModel
from app.models.mixins.ownership import OwnershipMixin


class Income(BaseModel,
             OwnershipMixin):
    __tablename__ = "incomes"

    title = Column(
        String(100),
        nullable=False
    )

    description = Column(
        String(255),
        nullable=True
    )

    amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    currency = Column(
        String(3),
        nullable=False,
        default="UZS"
    )

    income_date = Column(
        Date,
        nullable=False
    )
    category_id = Column(
        Integer,
        ForeignKey(
            "income_categories.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    owner = relationship(
        "User",
        back_populates="incomes"
    )
    category = relationship(
        "IncomeCategory",
        back_populates="incomes"
    )
