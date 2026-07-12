from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from app.models.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    username = Column(
        String(50),
        unique=True,
        index=True,
        nullable=False
    )

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    password_hash = Column(
        String(255),
        nullable=False
    )

    # One User -> Many Expenses
    expenses = relationship(
        "Expense",
        back_populates="owner",
        cascade="all, delete-orphan"
    )
    incomes = relationship(
        "Income",
        back_populates="owner",
        cascade="all, delete-orphan"
    )
    categories = relationship(
        "Category",
        back_populates="owner",
        cascade="all, delete-orphan"
    )
    income_categories = relationship(
        "IncomeCategory",
        back_populates="owner",
        cascade="all, delete-orphan"
    )
