from typing import Any

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from crm.common.enums import DealStage


class DealBase(BaseModel):
    name: str
    customer_id: int
    responsible_id: int
    price: int = Field(default=None, ge=0)
    stage: DealStage
    description: str | None = None


class DealCreate(DealBase):
    pass


class DealRead(DealBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class DealUpdate(BaseModel):
    name: str | None = None
    customer_id: int | None = None
    responsible_id: int | None = None
    price: int | None = Field(default=None, ge=0)
    stage: DealStage | None = None
    description: str | None = None

    @field_validator("name", "price", "stage", "customer_id", "responsible_id")
    @classmethod
    def prevent_explicit_null(cls, v: Any) -> Any:
        if v is None:
            raise ValueError("Field cannot be null")
        return v


class DealFilter(BaseModel):
    name: str | None = None
    customer_id: int | None = None
    responsible_id: int | None = None
    stage: DealStage | None = None
    description: str | None = None
    min_price: int | None = None
    max_price: int | None = None