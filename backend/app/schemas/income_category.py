from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class IncomeCategoryCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=50
    )


class IncomeCategoryUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=50
    )


class IncomeCategoryResponse(BaseModel):
    id: int
    name: str
    user_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
