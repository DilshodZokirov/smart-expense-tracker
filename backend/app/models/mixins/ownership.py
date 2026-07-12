from sqlalchemy import Column, Integer, ForeignKey


class OwnershipMixin:
    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )
